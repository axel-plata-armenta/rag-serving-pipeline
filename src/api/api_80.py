def process_api(payload: dict) -> dict:
    """Generated handler for api."""
    result = {**payload, 'processed': True}
    return result

def validate_schemas(payload: dict) -> dict:
    """Generated handler for schemas."""
    result = {**payload, 'processed': True}
    return result
