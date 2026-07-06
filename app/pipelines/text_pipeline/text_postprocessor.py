from app.pipelines.text_pipeline.text_rules import classify_violations


def postprocess_text_result(result: dict, original_text: str) -> dict:
    violation = classify_violations(original_text)

    if violation['categories']:
        # Override reason with proper classification
        result['reason']       = violation['reason']
        result['categories']   = violation['categories']
        result['keyword_hits'] = violation['keyword_hits']

        # Upgrade APPROVED to FLAGGED if keywords found
        if result['status'] == 'APPROVED':
            result['status'] = 'FLAGGED'
    else:
        result['categories']   = []
        result['keyword_hits'] = []

    return result
