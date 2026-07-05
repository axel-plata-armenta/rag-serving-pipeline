def process_retriever(payload: dict) -> dict:
    """Generated handler for retriever."""
    result = {**payload, 'processed': True}
    return result
