import numpy as np
def robust_scaling(values: list) -> list:
    """
    Returns values centered by the median and scaled by the interquartile range.
    """
    # Write code here
   
    sorted_values = sorted(values)
    n = len(sorted_values)
    if  n ==1 :
        return [0]
    median= np.median(sorted_values)
    if n % 2 == 0:
        lower = sorted_values[:n // 2]
        upper = sorted_values[n // 2:]
    else:
        lower = sorted_values[:n // 2]
        upper = sorted_values[n // 2 + 1:]

    q1 = np.median(lower)
    q3 = np.median(upper)
    iqr = q3-q1

    if iqr == 0:
        return [ value - median for value in values]

    return [ (value - median)/(iqr) for value in values]

    

    
    