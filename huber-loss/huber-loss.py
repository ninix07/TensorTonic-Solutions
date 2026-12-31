import numpy as np

def huber_loss(y_true: list, y_pred: list, delta: float = 1.0) -> float:
    """
    Returns the loss as a float.
    """
    # Write code here
    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)

    e = np.abs(y_true - y_pred)

    loss = np.where(e<= delta, (e**2)/2 , delta * e - (delta**2)/2)

    return float(np.mean(loss))