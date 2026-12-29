# Reparameterized Gaussian Sample

A denoiser learns from examples that contain a known amount of noise. It helps to keep the random draw separate from the numbers that control its **center** and **spread**. Then we can change either number while using exactly the same draw.

## Measuring a displacement

Standard Gaussian noise has mean zero and variance one. A draw of $-1.5$ means one and a half standard deviations below the center. For a Gaussian with mean $\mu=8$ and variance $\sigma^2=4$, the standard deviation $\sigma$ is 2. The displacement is therefore $-1.5\times 2=-3$, giving a sample of $8-3=5$.

The model stores the natural logarithm of the variance. This lets a model predict any real number while the corresponding variance stays positive. A log variance of zero means a variance of one, so a random displacement is still possible.

## A fixed draw and a changing model

With that draw held fixed, raising the mean from 8 to 9 raises the sample from 5 to 6. The dependence on the mean is ordinary arithmetic, so a training loss can carry a gradient through the sample back to the mean. The same principle applies to the spread. This separation is called **reparameterization**.

## Sharing parameters across rows

A diagonal Gaussian assigns a separate variance to each coordinate. A vector of three means can describe every row of a batch of five noise vectors. Broadcasting pairs each row with those same three means, producing a $5\times3$ array. The rows can still differ because their noise values differ.

## Common mistakes to avoid

- **Scaling by variance.** A variance of four stretches a displacement by two.
- **Treating negative log variance as invalid.** It describes a variance between zero and one.
- **Drawing new noise.** A different draw breaks the link between the supplied noise and the sample.
- **Overwriting the noise.** Training may need the original draw again as a target.