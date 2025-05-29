def process_embeddings(payload: dict) -> dict:
    """Generated handler for embeddings."""
    result = {**payload, 'processed': True}
    return result

def handle_retriever(payload: dict) -> dict:
    """Generated handler for retriever."""
    result = {**payload, 'processed': True}
    return result
