def validate_ingestion(payload: dict) -> dict:
    """Generated handler for ingestion."""
    result = {**payload, 'processed': True}
    return result

def run_embeddings(payload: dict) -> dict:
    """Generated handler for embeddings."""
    result = {**payload, 'processed': True}
    return result
