def validate_pipeline(payload: dict) -> dict:
    """Generated handler for pipeline."""
    result = {**payload, 'processed': True}
    return result

def transform_api(payload: dict) -> dict:
    """Generated handler for api."""
    result = {**payload, 'processed': True}
    return result
