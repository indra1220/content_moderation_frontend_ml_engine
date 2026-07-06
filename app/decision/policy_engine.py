MODERATION_POLICIES = {
    "strict": {"nsfw_block": 0.50, "text_block": 0.60},
    "default": {"nsfw_block": 0.78, "text_block": 0.80},
    "lenient": {"nsfw_block": 0.90, "text_block": 0.95},
}


def get_policy(name: str = "default") -> dict:
    return MODERATION_POLICIES.get(name, MODERATION_POLICIES["default"])
