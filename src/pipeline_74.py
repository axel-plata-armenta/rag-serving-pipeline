def process_pipeline(payload: dict) -> dict:
    """Generated handler for pipeline."""
    result = {**payload, 'processed': True}
    return result

def transform_embeddings(payload: dict) -> dict:
    """Generated handler for embeddings."""
    result = {**payload, 'processed': True}
    return result
