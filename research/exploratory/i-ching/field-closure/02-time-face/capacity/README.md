# Does the coupled action fix the contact sensitivity?

**One pair gives a half. Twelve simultaneous pairs can reverse the energy ordering.** The answer depends on how two face records are measured. With the real response of Proof 27 averaged over a single freely relaxed region, the constrained energy gives $\eta=1/2$. In a connected tetrahedron carrying the full signed pattern, the same local prescription can underestimate the weak-field cost by at least a factor of 4.56. The second calculation uses an explicit choice of twelve sampling regions. Both are tests of the static model.

## Energy and measurement

Use the dimensionless vacuum functional from [Proof 43](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/proofs/proof-43-vacancy-energy-field-stiffness-and-the-deep-field-limit). Write angle brackets for volume **averages** on a solid tetrahedron, $u=\nabla\phi$ in scaled units, $p$ for the real response, $b=|p|<1$ and $q=Tp$. The rows of $T$ are $w_i^T/2$ for four regular tips satisfying $w_i\cdot w_j=4[i=j]-1$. Accordingly $\sum_i q_i=0$ and $|q|=b$.

$$
 J=\left\langle\tfrac12|u-p|^2+D(b)\right\rangle,\qquad
 D(b)=-b-\log(1-b)-b^2/2=\sum_{m\ge3} b^m/m.
$$

Completing the square retains the full field work. Minimize over a single $H^1$ potential and response fields with specified mean components of $q$. The exterior potential is free up to an irrelevant constant. Holding responses fixed introduces external constraints. These experiments describe work under imposed readings. Passive experiments with a prescribed exterior potential require separate boundary data.

[Proof 48](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/proofs/proof-48-recursive-field-closure-and-conservation-of-the-source) requires compatible whole traces. Edge point values of response gradients are undefined for general weak fields. We therefore test volume averages. The choices of regions and the identification of the two readings as $2q_k,2q_\ell$ are hypotheses.

## One isolated pair

Hold the two readings averaged over the full volume at $s+d,s-d$. Zero sum forces the other two mean components of $q$ to be $(-s+h)/2,(-s-h)/2$. The squared length of the mean response is $s^2+(d^2+h^2)/2$. Jensen's inequality and monotonicity of $D$ bound $J$ below by $D(\sqrt{s^2+d^2/2})$. A constant response with $h=0$ and the affine field $u=p$ attains the bound whenever its radius is below one. Thus opposite and equal pairs of magnitude $a$ have ratio

$$
 R_1(a)=D(a/\sqrt2)/D(a)\longrightarrow 1/\sqrt8.
$$

This recovers the proposed half sensitivity for that protocol, including free variation of the field. If the drive or exterior trace is fixed, the affine test may be unavailable.

## Twelve simultaneous contacts

Let $\lambda_i=(1+w_i\cdot x)/4$ be barycentric coordinates. Assign the region where $i,j$ are largest and second largest to the [Study 21](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/tetrad-comparisons) contact $X_{ij}=(2w_i+w_j)/3$. Its incident faces omit $k,\ell$. The regions have equal volumes. Each contains two smaller tetrahedra, called flags, ordered by $\lambda_i\ge\lambda_j\ge\lambda_k\ge\lambda_\ell$ or its last-slot swap.

* **Equal control.** Require both region-averaged readings to equal $a$. The single-pair bound is attainable everywhere. Set $\phi=-2a(\lambda_{(1)}+\lambda_{(2)})$, using the two largest coordinates, and $p=\nabla\phi$. This potential is continuous and piecewise affine. Its energy is $J_+=D(a)$.
* **Signed control.** Require the averages of $2q_\ell,2q_k$ to be $a\chi,-a\chi$, where $\chi=\operatorname{sgn}(ijk\ell)$. Write $J_-$ for the infimum. The unit vector $P=\chi(w_\ell-w_k)/\sqrt8$ is unchanged by swapping the last two slots. The imposed readings give $\langle P\cdot p\rangle=a/\sqrt2$.

The independent signed optima would require $u=p=aP/\sqrt2$. Interchanging the largest two labels flips this vector parallel to their shared interface. A continuous potential cannot have that tangential jump. The next estimate quantifies the obstruction even for fields varying within each region.

## A bound for all compatible fields

Construct a field $U$ on each flag such that $P-U$ is divergence free with continuous normal component and zero exterior normal flux. Then $\langle(P-U)\cdot\nabla\phi\rangle=0$ by integration by parts for all compatible potentials.

For reproducibility, the flag vertices are $w_i,(w_i+w_j)/2,-w_\ell/3,0$. Let $m$ and $C$ be the uniform centroid and covariance of that flag, and $B=I-w_\ell w_\ell^T/3$. One explicit choice is

$$
 \sqrt2 U=\chi\left[
 \frac23 w_\ell\left(1-\frac{20}{11}(w_\ell\cdot x+1)\right)
 +\frac{1}{22} B C^{-1}(x-m)\right].
$$

The trace $\operatorname{tr}(BC^{-1})=80$ makes the divergence zero. On the outer face $w_\ell\cdot x=-1$, $U$ and $P$ have equal normal components. Across each internal face both vectors transform by the negative of the reflection fixing that face, preserving normal components. Direct integration gives $\langle |U|^2\rangle=4/11$ and $\langle |P-U|^2\rangle=7/11$. The verifier checks these identities exactly for all 24 flags.

Since $D(b)\ge b^3/3$, Cauchy–Schwarz and the preceding orthogonality give

$$
 \frac{a}{\sqrt2}=\langle U\cdot p+(P-U)\cdot(p-u)\rangle
 \le \frac{2}{\sqrt{11}}(3J)^{1/3}+\sqrt{14J/11}.
$$

This bound holds at finite amplitude and passes to the infimum. In the weak-field limit it implies

$$
 \boxed{\displaystyle\liminf_{a\downarrow0}\frac{J_-}{J_+}
 \ge (11/8)^{3/2}=1.6123304\ldots}
$$

**The bound also applies if only the total signed amplitude is fixed.** Assemble the real readings into a word array $b_{ijk\ell}=2\langle q_\ell\rangle_{ij}$, with regional averages. Then $\chi^T b/24=\sqrt2\langle P\cdot p\rangle$. The inequality used only this one number. Even if all other components can relax at fixed $\chi^T b/24=a$, the same obstruction remains.

The signed control is feasible. On each flag take $\phi=-3a\chi\min(\lambda_i-\lambda_j,\lambda_j-\lambda_k,\lambda_k-\lambda_\ell)$ and $p=\nabla\phi$. The potential vanishes on internal sorting faces. The three gaps are smallest on fractions $1/6,2/6,3/6$ of each flag, since the gaps multiplied by $1,2,3$ are its first three barycentric coordinates. Averaging the resulting three gradients over each contact gives the required readings. The radius is $3a/\sqrt2$, bounding the limiting upper ratio by $(9/2)^{3/2}$. The lower bound is sufficient to exclude the entire independent local family $R=\eta^{3/2}$ for $0\le\eta\le1$ under this collective protocol. The exact minimum remains undetermined.

If the pointwise settled law $p=u/(1+|u|)$ is imposed first, the lower bound still holds. Each trial has constant radius $b$ throughout its domain. Rescaling its potential by $1/(1-b)$ satisfies that law and adds only $b^4/[2(1-b)^2]$ to the density. Both leading comparisons survive. These rescaled trials need not solve an unforced vacuum equation at interfaces.

| Reading magnitude | Single opposite/equal | Collective lower bound |
|---:|---:|---:|
| 0.01 | 0.35277 | 1.16702 |
| 0.0001 | 0.35355 | 1.55725 |
| Limit | 0.35355 | 1.61233 |

## Interpretation and check

[Proof 27](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/proofs/collective-tetrad-settlement) fixes the four-face norm. [Proof 47](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/proofs/proof-47-dual-chamber-equilibrium-and-the-squared-vacancy-law) concerns two-pass transmission of nonnegative vacancies with angular weights. Its gains do not specify a map from signed complex records to $q$. The 36-site cell of [Study 19](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/native-transfer) has no independent pair of face records at each contact. [Study 22](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/aperture-source) adds the local interaction. None of these results selects this measurement or converts the static cost into its complex Hamiltonian. The comparison establishes why one pair alone cannot calibrate a coherent pattern across all twelve contacts.

Run `python -B capacity/check.py` from the study root with SymPy installed. Exact geometry checks and the finite-amplitude bounds are in `capacity/results.txt`. The lower bounds use bisection of the monotone inequality. No dynamical trajectory was fitted.
