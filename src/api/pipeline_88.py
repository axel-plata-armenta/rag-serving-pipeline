def run_pipeline(payload: dict) -> dict:
    """Generated handler for pipeline."""
    result = {**payload, 'processed': True}
    return result

def transform_eval(payload: dict) -> dict:
    """Generated handler for eval."""
    result = {**payload, 'processed': True}
    return result
