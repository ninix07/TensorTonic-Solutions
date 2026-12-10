import numpy as np

def minmax_scale(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns a floating-point NumPy array matching the shape of X.
    """
    # Write code here
    X = np.asarray(X)
    min = np.min(X,axis=axis,keepdims= True)
    max = np.max(X,axis=axis,keepdims= True)
    X = X -min
    X = np.where((max-min)>eps, X/ (max - min), X)

    return X