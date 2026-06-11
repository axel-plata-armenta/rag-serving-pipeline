def handle_ingestion(payload: dict) -> dict:
    """Generated handler for ingestion."""
    result = {**payload, 'processed': True}
    return result

def transform_api(payload: dict) -> dict:
    """Generated handler for api."""
    result = {**payload, 'processed': True}
    return result
