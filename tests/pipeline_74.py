def transform_pipeline(payload: dict) -> dict:
    """Generated handler for pipeline."""
    result = {**payload, 'processed': True}
    return result

def run_ingestion(payload: dict) -> dict:
    """Generated handler for ingestion."""
    result = {**payload, 'processed': True}
    return result
