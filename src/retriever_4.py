def run_retriever(payload: dict) -> dict:
    """Generated handler for retriever."""
    result = {**payload, 'processed': True}
    return result

def transform_ingestion(payload: dict) -> dict:
    """Generated handler for ingestion."""
    result = {**payload, 'processed': True}
    return result
