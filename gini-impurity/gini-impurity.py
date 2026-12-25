import numpy as np

def gini_impurity(y_left: list, y_right: list) -> float:
    """
    Returns the impurity as a float.
    """
    # Write code here
    l= len(y_left)
    r= len(y_right)
    n= l+r
    if n ==0:
        return 0
    y_left=  np.asarray(y_left)
    y_right = np.asarray(y_right)

    _,left_count= np.unique(y_left, return_counts=True)
    _,right_count = np.unique(y_right, return_counts=True)

    left_prob = left_count/ np.sum(left_count) if l else 0
    right_prob = right_count/ np.sum(right_count) if r else 0
    S_l = 1- np.sum(left_prob**2)
    S_r = 1- np.sum(right_prob**2)

    return (l*S_l/n) + (r*S_r/n)