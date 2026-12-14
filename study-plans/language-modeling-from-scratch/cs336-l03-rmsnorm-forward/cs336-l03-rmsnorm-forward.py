import torch

def rmsnorm(x: torch.Tensor, g: torch.Tensor, epsilon: float) -> torch.Tensor:
    """
    Returns the RMS-normalized tensor with the same shape and dtype as x.
    """
    den = x **2 +epsilon
    den = torch.mean(den,dim=-1, keepdim= True)

    return (x * torch.rsqrt(den)) * g
