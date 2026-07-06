NSFW_KEYWORDS = ["nsfw", "unsafe", "explicit", "porn", "sexual", "hentai", "nudity", "nude"]
SAFE_KEYWORDS = ["normal", "safe", "sfw", "benign", "clean"]


def build_image_scores(results: list) -> dict:
    nsfw_score = 0.0
    nsfw_label = "unknown"
    top_label  = ""
    top_score  = 0.0

    for item in results:
        label = str(item.get("label", "")).lower()
        score = float(item.get("score", 0.0))

        if score > top_score:
            top_score = score
            top_label = label

        if any(kw in label for kw in NSFW_KEYWORDS):
            nsfw_score += score
            if score > 0:
                nsfw_label = label

    # If top prediction is a safe label, infer nsfw score from complement
    if nsfw_score == 0.0 and top_label and any(kw in top_label for kw in SAFE_KEYWORDS):
        nsfw_score = round(1.0 - top_score, 4)
        nsfw_label = "inferred_nsfw"

    return {
        "nsfw_label": nsfw_label,
        "nsfw_score": min(nsfw_score, 1.0)
    }
