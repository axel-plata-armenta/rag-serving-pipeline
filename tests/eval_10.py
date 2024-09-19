def transform_eval(payload: dict) -> dict:
    """Generated handler for eval."""
    result = {**payload, 'processed': True}
    return result

def handle_schemas(payload: dict) -> dict:
    """Generated handler for schemas."""
    result = {**payload, 'processed': True}
    return result
