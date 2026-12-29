# Diagonal Gaussian KL Divergence

During diffusion training, a model can predict a distribution for a less noisy sample. If the true distribution puts substantial probability in a region where the model assigns almost none, that prediction should be costly. **KL divergence** measures this mismatch.

## The direction matters

Suppose the true distribution is $p$ and the model uses $q$. For a value $x$ drawn from $p$, the log density ratio $\log p(x)-\log q(x)$ measures the extra surprise under the model. Averaging this quantity over draws from $p$ gives the divergence in this exercise. Natural logarithms measure it in nats.

The average is nonnegative, even though the log ratio at an individual point can be negative. Identical distributions have zero divergence.

## A narrow prediction

Consider two Gaussians centered at zero. Let $p$ have variance 4 and $q$ have variance 1. Squared distances from zero average 4 under $p$, four times what $q$ expects. The log variance term also accounts for the different heights of the two densities. Together these give

$$
\mathrm{KL}(p\|q)=\tfrac12(4-1-\log 4)\approx0.807.
$$

In the other direction the variance ratio is $1/4$, and the divergence is about $0.318$. The narrower model penalizes distant samples especially heavily. If the centers differ too, their squared separation adds to the expected squared distance from the model's center.

## Independent coordinates

For a diagonal Gaussian, the joint density is a product of coordinate densities. Logarithms turn that product into a sum. A batch of shape $(2,3,4)$ describes six pairs of four-dimensional Gaussians, so it gives six divergences arranged in shape $(2,3)$.

## Common mistakes to avoid

- **Swapping the distributions.** The sampling distribution determines which regions matter most.
- **Using log variances as variances.** A log variance can be negative even though a variance must be positive.
- **Averaging coordinates.** Two independent copies of the same mismatch should double its cost.
- **Combining batch axes.** Separate pairs of Gaussians need separate divergences.