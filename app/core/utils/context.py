import uuid

def generate_request_id() -> str:
    """
    Generate a unique request ID using UUID4.
    
    :return: A unique request ID
    :rtype: str
    """
    return str(uuid.uuid4())

