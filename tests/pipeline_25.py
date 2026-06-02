def transform_pipeline(payload: dict) -> dict:
    """Generated handler for pipeline."""
    result = {**payload, 'processed': True}
    return result
