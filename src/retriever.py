def process_retriever(payload: dict) -> dict:
    """Generated handler for retriever."""
    result = {**payload, 'processed': True}
    return result

def handle_schemas(payload: dict) -> dict:
    """Generated handler for schemas."""
    result = {**payload, 'processed': True}
    return result
