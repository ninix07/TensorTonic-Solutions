import numpy as np

def matrix_factorization_sgd_step(U: list, V: list, r: float, lr: float, reg: float) -> list:
    """
    Returns the updated user and item vectors in a two-item list.
    """
    # Write code here
    U = np.asarray(U)
    V = np.asarray(V)
    e= r - np.dot(U,V)
 
    U_dash = U + lr * (np.dot(e,V)- np.dot(reg,U))
    V_dash = V + lr * (np.dot(e,U)- np.dot(reg,V))

    return [U_dash, V_dash]
    