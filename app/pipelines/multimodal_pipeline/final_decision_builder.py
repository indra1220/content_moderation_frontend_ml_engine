from app.pipelines.multimodal_pipeline.fusion_engine import fuse_results
from app.pipelines.multimodal_pipeline.cross_modal_validator import validate_cross_modal
from app.pipelines.multimodal_pipeline.consistency_checker import check_consistency


def build_final_decision(modality_results: list) -> dict:
    fused      = fuse_results(modality_results)
    validation = validate_cross_modal(modality_results)
    final      = check_consistency(fused, validation)
    return final
