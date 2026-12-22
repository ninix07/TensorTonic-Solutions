def linear_lr(step: int, total_steps: int, initial_lr: float, final_lr: float = 0.0, warmup_steps: int = 0) -> float:
    """
    Returns the learning rate as a float.
    """
    # Write code here
    if step < warmup_steps and warmup_steps > 0 :
        return initial_lr * step / warmup_steps

    elif warmup_steps <= step  and step < total_steps:
        return initial_lr + (step-warmup_steps)* (final_lr-initial_lr)/(total_steps-warmup_steps)

    else:
        return final_lr