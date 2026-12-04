import torch

def bottleneck_block(x: torch.Tensor, W1: torch.Tensor, W2: torch.Tensor, W3: torch.Tensor, Ws: torch.Tensor | None) -> torch.Tensor:
    """
    Returns the bottleneck residual-block output with shape (batch, out_channels) and the dtype of x.
    """
    sx = x
    if Ws is not None:
        sx= x @ Ws

    return torch.relu(torch.relu(torch.relu(x@W1)@W2)@W3 + sx)
    
