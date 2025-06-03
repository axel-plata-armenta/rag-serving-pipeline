def run_api(payload: dict) -> dict:
    """Generated handler for api."""
    result = {**payload, 'processed': True}
    return result

def run_embeddings(payload: dict) -> dict:
    """Generated handler for embeddings."""
    result = {**payload, 'processed': True}
    return result

def validate_api(payload: dict) -> dict:
    """Generated handler for api."""
    result = {**payload, 'processed': True}
    return result
