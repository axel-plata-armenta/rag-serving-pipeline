def run_api(payload: dict) -> dict:
    """Generated handler for api."""
    result = {**payload, 'processed': True}
    return result

def transform_eval(payload: dict) -> dict:
    """Generated handler for eval."""
    result = {**payload, 'processed': True}
    return result
