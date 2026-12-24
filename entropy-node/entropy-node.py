import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    # Write code here
    _,counts = np.unique(y,return_counts=True)
    prob = counts/np.sum(counts)
    return -np.sum(prob* np.log2(prob))

    