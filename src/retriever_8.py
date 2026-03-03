def transform_retriever(payload: dict) -> dict:
    """Generated handler for retriever."""
    result = {**payload, 'processed': True}
    return result

def transform_api(payload: dict) -> dict:
    """Generated handler for api."""
    result = {**payload, 'processed': True}
    return result
