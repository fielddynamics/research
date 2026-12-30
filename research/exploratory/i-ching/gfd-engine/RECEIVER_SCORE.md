# Does a second cube reward the full swing?

A resolved neighbour gives a direct test with no efficiency denominator. Put all power in cell 0 and measure the fraction in cell 1. The best long-time source in the signed family has **zero isolated swing**. A short observation favours a very different source.

Use two linear refined cells, zero depth penalty, one port and coupling $\kappa>0$. Let $u=(\chi,\chi,0)/\sqrt{48}$ and $v=(\chi,-\chi,0)/\sqrt{48}$ be the chamber-even and chamber-odd [signed Pascal modes](SWING.md). Launch

$$z(0)=\sqrt{1-p}\,u+e^{i\phi}\sqrt p\,v$$

in the source. The comparison is with the *isolated* optimal family $p=1/2$, allowing any phase. Once the bond is active the field can leave the signed subspace. We do not assume a periodic orbit of the pair.

## Exact long-time answer

For every resolved port the infinite-time mean receiving fraction is

$$\overline{P_1}=\frac12\left(1-\frac9{13}p\right).$$

It is $1/2$ for the even launch, $17/52$ for a balanced launch and $2/13$ for the odd launch. The result concerns power stored in the receiver. Net signed flux averaged over infinite time is zero by boundedness. For zero coupling or a uniform interface the receiver stays empty for this whole family. Taking infinite time first and taking the coupling to zero first give different answers.

**Reduction.** Exchange A and B in the receiver and reverse its three directional origins. The local operator is unchanged and the transformed cross block is symmetric. In each chamber restrict to the seven alternating orbit sums of permutations fixing the selected port. Each sum has squared norm six. With the two chambers this gives 14 orthonormal columns after normalization, with zero origin entries. Direct integer multiplication in [receiver_score.py](receiver_score.py) verifies invariance for all four ports and both interface laws. In this sector the pair has identical diagonal blocks $A$ and off-diagonal blocks $\kappa C$, where $C$ has the single nonzero entry $C_{22}=2/3$ in the verifier's one-based ordering. Uniform coupling gives the zero block.

For a unit launch vector $s$ in these coordinates the receiver field is

$$\tfrac12(U_+-U_-)s,\qquad U_\pm=\exp[-it(A\pm\kappa C)].$$

Its power is $(1-\operatorname{Re}\langle U_+s,U_-s\rangle)/2$. Only matching eigenvalues contribute to the infinite-time mean of the inner product. Since $C$ has rank one, the characteristic polynomials have the form $f\pm\kappa b$. For every nonzero coupling their common factor is the gcd of $f$ and $b$. Exact calculation at unit coupling gives just $\lambda-5$. The common normalized eigenvector is proportional to

    (2, 0, 1, 2, 0, 0, −2, −1, 3, 1, −1, 0, 0, 1).

It has squared norm 26 before normalization and lies in the kernel of the port. Its squared overlaps with $u,v$ are 0 and $9/13$. Thus the shared part of the two evolutions contributes $9p/13$ to the mean inner product. This proves the result.

## Reading the receiver at a chosen time

Let the receiver fields from $u,v$ be the columns of $Y(t)$ and define

$$Y^\dagger Y=\begin{pmatrix}a&c\\\bar c&b\end{pmatrix},\qquad h=\sqrt{(a-b)^2/4+|c|^2}.$$

The largest possible fraction is $(a+b)/2+h$. The largest balanced fraction is $(a+b)/2+|c|$. When $h>0$, the optimal odd fraction is $1/2+(b-a)/(4h)$, with relative phase $-\arg c$ when $c\ne0$. For the mean over $[0,t]$, average the matrix first and optimize once for the entire interval.

| Time | Best odd fraction | Best received | Best balanced | Best odd fraction for interval mean |
|---:|---:|---:|---:|---:|
| 0.5 | 0.517278 | 0.021664 | 0.021658 | 0.507663 |
| 1 | 0.634863 | 0.051630 | 0.050793 | 0.567824 |
| 2 | 0.850294 | 0.114335 | 0.105158 | 0.842833 |
| 3 | 0.986964 | 0.178236 | 0.150573 | 0.882216 |
| 10 | 0.000005 | 0.520667 | 0.315314 | 0.006762 |

These finite-time values use unit coupling. At early times the receiver matrix has every entry equal to $t^2/18$ to leading order. The first diagonal mismatch is $b-a=(32/405)t^6+O(t^8)$ by direct expansion. Thus the optimal odd fraction starts at $1/2+(16/45)t^4+O(t^6)$. The leading optimum localizes on the exposed A chamber. The isolated B launch has a delay because it must first transfer to A.

Run `OPENBLAS_NUM_THREADS=1 python -B receiver_score.py` for exact reductions, Taylor coefficients, the common spectral factor and comparisons of the reduced propagator with the two-cell engine at all four ports.
