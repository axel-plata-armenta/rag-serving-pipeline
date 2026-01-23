def process_embeddings(payload: dict) -> dict:
    """Generated handler for embeddings."""
    result = {**payload, 'processed': True}
    return result

def transform_api(payload: dict) -> dict:
    """Generated handler for api."""
    result = {**payload, 'processed': True}
    return result
