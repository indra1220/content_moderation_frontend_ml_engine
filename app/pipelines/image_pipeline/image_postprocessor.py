# Map raw model labels → human-readable violation categories
_LABEL_CATEGORY_MAP = {
    'nsfw':             'Explicit / NSFW Content',
    'explicit':         'Explicit / NSFW Content',
    'porn':             'Pornography',
    'pornography':      'Pornography',
    'hentai':           'Animated Sexual Content',
    'nudity':           'Nudity',
    'nude':             'Nudity',
    'sexual':           'Sexual Content',
    'sexy':             'Sexual Content',
    'suggestive':       'Suggestive Content',
    'violence':         'Violence / Gore',
    'gore':             'Violence / Gore',
    'blood':            'Violence / Gore',
    'graphic':          'Graphic Content',
    'unsafe':           'Unsafe Content',
    'inferred_nsfw':    'Potentially Explicit Content',
}


def _classify_image_label(top_label: str, nsfw_score: float) -> list:
    """Return list of violation category strings based on model label + score."""
    if not top_label:
        return []

    label_lower = top_label.lower()

    # Direct label match
    for key, category in _LABEL_CATEGORY_MAP.items():
        if key in label_lower:
            return [category]

    # Score-based fallback when label is ambiguous
    if nsfw_score >= 78:
        return ['Explicit / NSFW Content']
    if nsfw_score >= 22:
        return ['Potentially Explicit Content']

    return []


def postprocess_image_result(result: dict) -> dict:
    top_label  = result.get('top_label', '') or ''
    nsfw_score = float(result.get('scores', {}).get('nsfw', 0.0))
    status     = result['status']

    categories = []

    if status in ('BLOCKED', 'FLAGGED'):
        categories = _classify_image_label(top_label, nsfw_score)

        # Build descriptive reason from categories
        if categories:
            result['reason'] = f"{', '.join(categories)} detected"
        elif status == 'BLOCKED':
            result['reason'] = 'Explicit visual content detected'
        else:
            result['reason'] = 'Potentially inappropriate visual content'

        result['violation_reason'] = result['reason']
    else:
        result['violation_reason'] = None

    result['categories'] = categories
    return result
