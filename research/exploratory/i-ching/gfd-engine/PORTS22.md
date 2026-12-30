# What does the center actually send?

**A single outgoing bond still distinguishes all sixteen inputs at time 12.** The two outputs together carry substantial variation within each parity. A receiver with access to the entire instantaneous drive could use a library of known signals to distinguish the inputs. A much simpler receiver that measures one filtered norm faces a quantitative limit.

## The native coupling

Use the aligned four-leaf preparation of [Study 21](RELAY21.md) on 17 cells. Let $x_w$ be the center's 132 complex amplitudes for word $w$ at a fixed time. The contributions to the equations at the two unused neighbors are

$$
y_w=\frac{1}{\sqrt6}
\begin{pmatrix}H_{1,0}\\H_{2,0}\end{pmatrix}x_w .
$$

Only the 26 structurally active rows are retained. The normalization divides by the initial field norm. This is an instantaneous term in $i\dot z$, in inverse model time. The actual neighbor also evolves internally and can feed back. We keep every connection intact and measure the term passively.

The [resolved interface](INTERFACE.md) at each port has rank 13. It samples exactly one first digit $c$ of the I Ching tile labels, 0 on the first link and 1 on the second. The Yang Hui launch mark flips one whole group of constant $c$. Hence, on **one** link, the ideal marked and unmarked source templates differ by at most a global sign in their instantaneous drives. Comparing two links retains their relative phase.

For a centered pure A-chamber signed shell $\chi$, let $p$ denote its normalized joint drive. Marking $c=0$ gives $q$ by negating the first link. Marking $c=1$ gives $-q$. The two links have equal norm by reflection, so $p^\dagger q=0$. A pure B-chamber signed shell at this center contributes zero to both links at launch because its facing patches have repeated digits. This statement concerns the instantaneous center geometry. Internal evolution can subsequently change the drive.

Under $S=(01)$ the outgoing links swap and their tile labels transform together. The ideal unmarked drive is odd and the relative-sign drive $q$ is even. Thus 0000, whose field is $S$-odd, has zero projection onto $q$ for every regular time. Over all words and sampled times through 12, the largest observed $|q^\dagger y|/\|y\|$ for nonzero outputs was 0.29121. No sample reproduced the marked direction of this candidate alphabet.

## Distinguishability versus regeneration

Compare two drives with arbitrary common phase per word using

$$
d(y,v)^2=\|y\|^2+\|v\|^2-2|y^\dagger v|.
$$

For a joint read there is one overall phase and a shared reference between links. We keep the magnitude of the drives. The within-class diameter measures departure from identical emissions up to phase. A zero diameter in each class and a positive distance between classes would give two standardized outputs at that time.

| Drives at time 12 | Minimum across parity | Maximum within parity | Minimum over all distinct pairs |
|---|---:|---:|---:|
| Link to 1 | 0.013364 | 0.046739 | 0.013364 |
| Links to 1 and 2 | 0.021818 | 0.066099 | 0.021818 |

Across the 241 samples, the within-class diameter always equals or exceeds the minimum across parity. This rules out the exact two-output condition at these samples. It leaves open selective reads and the effect of accumulating signals over time.

## A bound on every passive linear filter followed by one norm

Let $L$ be any complex linear map of operator norm at most one. It may mix both output links and use any number of output coordinates. At a fixed time define

$$
\Delta=\langle y y^\dagger\rangle_{\mathrm{odd}}-
       \langle y y^\dagger\rangle_{\mathrm{even}},\qquad
B^2=\max\left(\sum_{\lambda_i>0}\lambda_i,
               -\sum_{\lambda_i<0}\lambda_i\right)
$$

where $\lambda_i$ are the eigenvalues of $\Delta$. Each mean uses eight preparations. The absolute difference of the means of $\|Ly\|^2$ is $|\mathrm{tr}(L^\dagger L\Delta)|\le B^2$, since the diagonal of $L^\dagger L$ in the eigenbasis is between zero and one. If every member of one class exceeds every member of the other in norm by at least $g>0$, the corresponding difference of mean squares is at least $g^2$. Thus **any such amplitude gap obeys $g\le B$**, in either ordering.

For linear evolution the drives are affine in four independent input signs, making the outer product at most quadratic. Averaging against the product of all four signs gives exactly zero, hence $B=0$. This also precludes two distinct phase-independent standard output vectors under linear evolution. Distinct vectors modulo phase have different rank-one outer products.

| Available drives | Largest sampled bound | Bound at time 12 |
|---|---:|---:|
| Link to 1 | 0.001648 | 0.001611 |
| Links to 1 and 2 | 0.002492 | 0.002381 |

Even a filter selected separately at each sample cannot reach a 0.010 amplitude gap on these drives. The figure is an experimental benchmark in the stated units. The bound does not apply to comparing multiple norms, adding a reference signal, memory, or nonlinear evolution inside the receiving cell. The small four-input signal and the larger pairwise distances answer different questions.

Run **OPENBLAS_NUM_THREADS=1 python -B ports22.py**. The audit checks support, rank, launch signs, reflection identities, agreement under tenfold solver tolerance refinement, and a matrix-exponential linear control.
