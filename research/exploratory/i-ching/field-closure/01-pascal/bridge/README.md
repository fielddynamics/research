# Reading the 12 contacts at greater depth

This note joins the [recursive geometry](../pascal/README.md) to the [native dynamics](../native/README.md). The signed maximum shell consists of 24 words. Its share of the entire multinomially weighted population tends to zero.

## 1. What survives at a contact?

Use the Pascal note's corners $v_i$. Write $m=n-3$ for $n\ge3$. Put amplitude $\varepsilon_{ijk\ell}$ on each word $ijk\ell^m$ and zero elsewhere. Here $\ell^m$ means $m$ copies of the missing digit. The permutation sign is positive on 0123. This array $a_n$ extends $a_3=\chi$ by the order of the four unequal corner totals. Scalar coefficients alone do not prescribe any signs.

For each ordered pair $ij$, order $k,\ell$ so that $ijk\ell$ has positive sign. The opposite signs occur at

$$p_+=P_{ij}-2^{-n}v_\ell,\qquad p_-=P_{ij}-2^{-n}v_k.$$

Thus $2^n(p_+-p_-)=v_k-v_\ell$, perpendicular to $P_{ij}$. For differentiable $f$,

$$2^n[f(p_+)-f(p_-)]\longrightarrow (v_k-v_\ell)\cdot\nabla f(P_{ij}).$$

Unscaled differences vanish. The rescaled difference measures exactly the tangent direction of the leading spread in the weighted population. The buried points $P_{ij}$ and the Study 21 aperture points $X_{ij}$ share pair labels but occupy different positions. Relating their fields requires a physical map.

## 2. Exact Walsh rule

Let $H$ have row and column zero all positive, positive diagonal and all other entries $-1$. Set $W_n=(H/2)^{\otimes n}$. Let $\tau$ be the two-bit XOR of the suffix of an output word, with empty XOR zero. Then

$$
(W_n a_n)_{abc\,y_4\ldots y_n}=-2^{4-n}\varepsilon_{abc\tau}.
$$

The sign is zero for repeated labels. By the character identity $\prod_{r=4}^n H_{y_r\ell}=H_{\tau\ell}$, the sum over 24 inputs is $2^{-n}$ times the determinant of $H$ with rows $a,b,c,\tau$ in order. The determinant of $H$ is $-16$. At $n=3$ six outputs survive. At every $n\ge4$ there are $24\cdot4^{n-4}$, preserving squared norm 24.

Let $C$ sum the suffix at fixed first three slots, and $L$ sum the third slot at fixed ordered pair of different first labels. Use unnormalized sums. Then

$$L W_3 C a_n=2v^{(0)},\qquad L C W_n a_n=0\quad(n\ge4).$$

Indeed $C a_n=\chi$. After the full read, each $\tau$ occurs $4^{m-1}$ times and $C W_n a_n=-2^{n-4}\chi$. At depth three both orders give $2v^{(0)}$. Selecting just zero frequency on all extra slots would recover the first signal up to scale. Summing over all frequencies implements a different measurement.

**Where did the triangle go?** Write $v^{(t)}_{ij}=\chi_{ijt}$. Each vector circulates around the three labels excluding $t$, with $v^{(0)}$ positive around $1\to2\to3\to1$. Summing only over suffixes of XOR $t$ and applying $L$ gives $2^{m-1}v^{(t)}$ for $m\ge1$, by exchanging $t$ and the remaining index in the determinant. The four oriented triangles sum to zero. In twelve directed-edge coordinates their Gram matrix is $8I-2J$ with $J$ all ones. They span the three-dimensional divergence-free antisymmetric subspace of the tetrahedral graph.

Each has zero row and column sums and transposes to its negative. The Study 19 cell therefore gives $H_{36}v_A^{(t)}=H_{36}v_B^{(t)}=v_A^{(t)}+v_B^{(t)}$. A prepared triangle transfers completely from TetB to TetA at $\pi/2$ up to sign. Bond current requires a separate phase-sensitive observable.

## 3. A diagnostic for the signed component

For arbitrary complex inner amplitudes $b_{ijk}$ define

$$
(D_t b)_{ij}=\sum_k ([k=t]-1/4)b_{ijk}.
$$

Here $T$ has the four tetrahedral sign vectors as rows, divided by two. The four masks are the columns of the Proof 27 projector $TT^*=I-J/4$. Applying them to the third label before summing is a proposed probe. For the pure signed pattern $D_t\chi=v^{(t)}$. For any input,

$$
s_t=\langle v^{(t)},D_t b\rangle/6,\qquad \frac14\sum_t s_t=\frac{\langle\chi,b\rangle}{24}=\alpha.
$$

Sum over $t$ and use $\sum_t v^{(t)}=0$ to cancel the background. This estimates complex signed amplitude even with other modes present. In the [Study 20](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/pascal-selection) control with six signs flipped, direct and Walsh-first signals match those of $\chi$. The new scores are $(1,1/3,1/3,1/3)$ versus $(1,1,1,1)$. Their averages distinguish the states. Certifying purity also requires the norm or other information.

**A reciprocal implementation.** In the native note's notation, replace the aperture-to-TetB link $MR$ by $M(R\pm\lambda D_t)$, including its adjoint in the reverse direction. Run each sign from the same state. The initial slopes of the TetB lateral vector satisfy

$$
\frac{\langle v^{(t)},\dot z_B^+-\dot z_B^-\rangle}{12i\lambda}=s_t.
$$

This follows from $Mv^{(t)}=-v^{(t)}$ and $i\dot z=Hz+N(z)$. On the pure signed start with empty cell the initial TetB derivative is $\pm i\lambda v^{(t)}$. The original link gives zero. The test requires lateral phases, equal preparations and a controllable coupling. It gives a sufficient symmetry-breaking change. The model has yet to supply that change autonomously.

Alternatively, if all pair outputs are accessible, use unweighted sums and one weighting $z=(-3,-1,1,3)/\sqrt{20}$. Each pair gives two equations in its two records with determinant $z_\ell-z_k\ne0$. The smallest absolute gap is $1/\sqrt5$, optimal among centered unit real four-vectors. With adjacent sorted gaps at least $g$, the six squared pair differences sum to at least $20g^2$ and equal four for a centered unit vector.

### Control protocol

1. Compare the pure pattern, the pattern with the six signs starting with 0 reversed, and a zero input. Use equal preparation norms for the first two trials.
2. Record direct and Walsh-first loads. They should coincide across the two nonzero preparations. Measure the signed initial slopes with the four reversible masks. Keep complex phase referenced to the same clock.
3. Compare the following numbers before any overall rescaling. Swapping the perturbed tip from 0 to another label should move the exceptional score with it.

| Input | $s_0$ | $s_1$ | $s_2$ | $s_3$ | Mean |
|---|---:|---:|---:|---:|---:|
| Pure sign | 1 | 1 | 1 | 1 | 1 |
| Six signs reversed | 1 | 1/3 | 1/3 | 1/3 | 1/2 |
| Zero | 0 | 0 | 0 | 0 | 0 |

These are predictions for the stated intervention. A passive measurement using the unmodified port filters has no such guarantee.

## 4. A conditional value of the difference sensitivity

[Proof 27](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/proofs/collective-tetrad-settlement/PROOF.md) supplies a zero-sum real four-face response $q$ with capacity $\|q\|$. [Proof 43](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/proofs/proof-43-vacancy-energy-field-stiffness-and-the-deep-field-limit) gives the increasing occupancy cost $W(r)=-r-\log(1-r)$. Identify two components of one local response with the two observed records divided by two. This normalization makes equal records of unit magnitude reach the capacity boundary. With mean $s$ and half-difference $d$, the only remaining freedom is $t$,

$$
q=(s+d,s-d,-s+t,-s-t)/2,\qquad
\|q\|^2=|s|^2+(|d|^2+|t|^2)/2.
$$

If the unseen pair can relax without a differential drive or other constraints, it minimizes cost at $t=0$. This yields **$\eta=1/2$** in [Study 22](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/aperture-source). In the real static law this minimum is attainable locally. Set $u=T^T q/(1-\|q\|)$ and use a vacuum affine potential with this constant dimensionless gradient. Then $Tu/(1+\|u\|)=q$. This proves feasibility at one contact only.

For the extra cost after subtracting the quadratic, $W(r)-r^2/2=r^3/3+O(r^4)$. Opposite and equal records therefore give a ratio tending to $1/\sqrt8$. If we also adopt the complex norm extension and Study 22's normalized Hamiltonian, the unit experiment predicts $\operatorname{Im}\alpha/t^4\to1/48$ with $t$ now denoting time. The finite-time simulation checks this implication inside the assumed model.

**What would change the prediction?** If the hidden contrast obeys $t=d$, the same four-face metric gives $\eta=1$. If a pair records two copies of one scalar at a single point, the difference is unavailable. If the entire cell shares one vector $q$ and each record uses only its omitted face label, its signed projection vanishes by permutation cancellation. [Proof 48](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/proofs/proof-48-recursive-field-closure-and-conservation-of-the-source) uses compatible whole-boundary traces. Presuming independent local vectors there would change the model. Both the existence of local records and their conversion from static work to complex dynamics remain open.

The decisive test is to hold the two specified face components fixed, vary the other two in the full cell with its existing constraints, and compare the opposite/equal excess cost as amplitude decreases. Establish the record map and subtract the same model's quadratic Hessian first. Compare with $1/\sqrt8$ without fitting a trajectory. Checking a simulation that fixes the hidden contrast to zero only tests the reduction itself.

## Reproduction

Run **python -B bridge/check.py** from the study root. The [log](results.txt) includes complete depth-three through depth-nine Walsh transforms, the four probes as full linear maps, the two sign controls, static energy ratios and the conditional $\eta=1/2$ evolution. All results use dimensionless model units.
