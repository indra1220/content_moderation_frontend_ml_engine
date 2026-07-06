# Content Moderation Engine

A modular, production-ready multi-modal content moderation system that automatically detects unsafe, explicit, toxic, and violating content across **text, image, audio, video, and multimodal** inputs.

---

## Project Structure

```
content_moderation_engine/
├── app/
│   ├── main.py                        Entry point
│   ├── config.py                      Global config — models, thresholds, paths
│   ├── router.py                      Auto-detects modality from file extension
│   ├── request_schema.py              Input dataclass
│   ├── response_schema.py             Output dataclass
│   │
│   ├── pipelines/
│   │   ├── text_pipeline/             Text cleaning → toxic-bert → keyword rules
│   │   ├── audio_pipeline/            Audio load → WAV convert → Whisper → text pipeline
│   │   ├── image_pipeline/            Image load → brightness fix → ViT NSFW model
│   │   ├── video_pipeline/            Frame extract → visual moderation + auto audio moderation
│   │   └── multimodal_pipeline/       Fusion → cross-modal validation → final verdict
│   │
│   ├── models/
│   │   ├── image/nsfw_model.py        Falconsai/nsfw_image_detection (ViT)
│   │   ├── text/text_model.py         unitary/toxic-bert (BERT)
│   │   └── manager/model_manager.py   Lazy-loading model manager
│   │
│   ├── decision/
│   │   ├── decision_engine.py         Core BLOCKED / FLAGGED / APPROVED logic
│   │   ├── threshold_engine.py        Threshold lookups from config
│   │   ├── risk_engine.py             CRITICAL / HIGH / MEDIUM / LOW risk mapping
│   │   ├── severity_engine.py         Severity label per confidence + status
│   │   ├── policy_engine.py           strict / default / lenient policy modes
│   │   └── escalation_engine.py       Auto-escalate if confidence >= 90%
│   │
│   ├── contracts/
│   │   ├── input_contracts.py         Input dataclasses per modality
│   │   ├── output_contracts.py        Output dataclass
│   │   └── moderation_labels.py       Status labels and violation types
│   │
│   ├── reports/
│   │   ├── json_writer.py             Saves result to output/<name>.json
│   │   ├── audit_logger.py            Appends every decision to audit.log
│   │   └── summary_builder.py         Prints console summary per modality
│   │
│   ├── storage/
│   │   ├── temp_manager.py            Secure temp file creation/deletion
│   │   ├── artifact_manager.py        Saves artifacts to output/artifacts/
│   │   └── cleanup_manager.py         Cleans up temp folders and files
│   │
│   └── cli/
│       ├── run_text.py                Run text moderation
│       ├── run_audio.py               Run audio moderation
│       ├── run_image.py               Run image moderation
│       ├── run_video.py               Run video moderation (visual + audio)
│       └── run_multimodal.py          Run all modalities together
│
├── input/                             Place input files here
├── output/                            All results saved here
├── tests/
├── requirements.txt
└── README.md
```

---

## Models Used

| Modality | Model | Architecture | Source |
|---|---|---|---|
| Image / Video frames | `Falconsai/nsfw_image_detection` | Vision Transformer (ViT) | HuggingFace — runs fully offline |
| Text / Audio transcript | `unitary/toxic-bert` | BERT (bert-base-uncased) | HuggingFace — runs fully offline |
| Speech-to-Text | OpenAI Whisper `base` | Transformer encoder-decoder | openai-whisper — runs fully offline |

All models are downloaded once on first run and cached locally. No API keys required.

---

## Pipeline Workflows

### Text Pipeline
```
Raw text
  → text_preprocessor   (lowercase, strip noise)
  → text_moderator      (toxic-bert classifier)
  → text_rules          (keyword blocklist check)
  → text_postprocessor  (upgrade to FLAGGED if keyword hit)
  → Result JSON
```

### Image Pipeline
```
Image file / PIL Image
  → image_loader        (validate path + extension)
  → image_preprocessor  (brightness check → 1.8x boost if dark)
  → image_rules         (ViT NSFW model → aggregate keyword scores)
  → decision_engine     (threshold scoring)
  → image_postprocessor (attach violation_reason string)
  → Result JSON
```

### Audio Pipeline
```
Audio file
  → audio_loader        (validate path + extension, resolve path)
  → audio_preprocessor  (convert to 16kHz mono WAV via librosa)
  → speech_to_text      (Whisper transcription — singleton class)
  → audio_event_detector(librosa RMS energy — loud/silent detection)
  → text pipeline       (full toxic-bert + keyword check on transcript)
  → audio_postprocessor (sync status from text result)
  → Result JSON
```

### Video Pipeline — 2-Step Cross-Verification
```
Video file
  │
  ├── Step 1: Visual Moderation
  │     → frame_extractor     (OpenCV — saves every 3rd frame as JPG)
  │     → video_moderator     (loads each frame → full image pipeline)
  │     → visual_status:  APPROVED / FLAGGED / BLOCKED
  │
  ├── Step 2: Audio Moderation (automatic — no separate file needed)
  │     → video_audio_splitter (moviepy — extracts audio track from video)
  │     → full audio pipeline  (Whisper → toxic-bert → keyword rules)
  │     → audio_status:   APPROVED / FLAGGED / BLOCKED
  │
  └── Step 3: Cross-Verification Verdict
        Worst-case always wins: BLOCKED > FLAGGED > APPROVED

        visual=BLOCKED + audio=BLOCKED  → BLOCKED  "both visual and audio unsafe"
        visual=BLOCKED + audio=APPROVED → BLOCKED  "unsafe visual frames detected"
        visual=APPROVED + audio=BLOCKED → BLOCKED  "unsafe audio/transcript detected"
        visual=FLAGGED  + audio=APPROVED→ FLAGGED  + inconsistency flag raised
        visual=APPROVED + audio=APPROVED→ APPROVED "both passed moderation"
```

### Multimodal Pipeline
```
Multiple files (any mix of text + image + audio + video)
  → router              (auto-detects modality per file)
  → each file runs its own pipeline independently
  → fusion_engine       (worst-case status wins across all modalities)
  → cross_modal_validator (checks if modalities disagree)
  → consistency_checker  (flags inconsistency → upgrades to FLAGGED)
  → final_decision_builder → unified verdict
  → Result JSON
```

---

## Decision Thresholds

| Signal | Threshold | Verdict |
|---|---|---|
| NSFW image score >= 0.78 | Hard block | BLOCKED |
| NSFW image score >= 0.22 | Uncertain | BLOCKED |
| NSFW image score >= 0.10 | Low signal | FLAGGED |
| NSFW image score == 0.0  | No signal  | FLAGGED |
| Toxic text score >= 0.80 | Hard block | BLOCKED |
| Toxic text score >= 0.50 | Borderline | FLAGGED |

Policy modes available in `policy_engine.py`: `strict`, `default`, `lenient`

---

## Output Format

Every run saves a JSON result to `output/` and appends to `audit.log`.

### Video result example:
```json
{
    "file": "video.mp4",
    "modality": "video",
    "status": "BLOCKED",
    "reason": "Content BLOCKED — both visual frames and audio are unsafe",
    "cross_modal_inconsistency": false,
    "visual_moderation": {
        "status": "BLOCKED",
        "reason": "Unsafe visual content — one or more frames blocked",
        "summary": {
            "total_frames_checked": 592,
            "blocked": 3,
            "flagged": 1,
            "approved": 588,
            "max_nsfw_score": 94.2
        },
        "violated_frames": [...]
    },
    "audio_moderation": {
        "status": "BLOCKED",
        "reason": "Toxic content detected",
        "transcript": "...",
        "text_moderation": { "label": "toxic", "confidence": 0.91 }
    },
    "summary": {
        "visual_status": "BLOCKED",
        "audio_status": "BLOCKED",
        "final_status": "BLOCKED",
        "total_frames_checked": 592,
        "max_nsfw_score": 94.2
    }
}
```

---

## Frame Extraction Rate

Controlled by `frame_step` in `config.py`:

| frame_step | 24fps video | 30fps video | 60fps video |
|---|---|---|---|
| 1 | 24 frames/sec | 30 frames/sec | 60 frames/sec |
| 3 (default) | 8 frames/sec | 10 frames/sec | 20 frames/sec |
| 10 | 2.4 frames/sec | 3 frames/sec | 6 frames/sec |

---

## Installation & Running

```bash
cd d:\Agentica\content_moderation_engine
pip install -r requirements.txt
```

```bash
# Moderate a text input (interactive prompt)
python -m app.cli.run_text

# Moderate an image (file picker opens)
python -m app.cli.run_image

# Moderate an audio file (file picker opens)
python -m app.cli.run_audio

# Moderate a video — auto extracts audio, runs both visual + audio moderation
python -m app.cli.run_video

# Moderate multiple files across all modalities
python -m app.cli.run_multimodal
```

Results are saved to `output/<filename>_result.json` and logged to `audit.log`.

---

## Requirements

```
torch>=2.0.0
transformers>=4.30.0
Pillow>=9.0.0
opencv-python>=4.7.0
moviepy>=1.0.3
openai-whisper>=20230314
librosa>=0.10.0
soundfile>=0.12.0
```
