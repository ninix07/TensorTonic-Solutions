def value_multiplication_node(left: dict, right: dict, output_id: str) -> dict:
    """
    Returns the node dictionary with id, data, grad, op, and parents.
    """
    return {'id': output_id,'data':left.get("data",None) * right.get("data",None),'grad':0.0,'op':'*','parents':[left,right]}
