def transform_retriever(payload: dict) -> dict:
    """Generated handler for retriever."""
    result = {**payload, 'processed': True}
    return result
