# Does circulation carry a distinct energy or source?

**Linear energy cannot distinguish the TIME vortex from a standing wave in its eigenspace.** At fixed power the optional contact energy favours either handed vortex within a specific two-dimensional plane. Three external port measurements recover the squared current from their directional variation. These are distinct quantities.

## Controls at equal energy

Take the normalized [positive vortex](SWIRL.md) $w$ of energy $E=1.41348327054$ and the orthonormal real columns $X=\sqrt{2}\operatorname{Re}w$, $Y=\sqrt{2}\operatorname{Im}w$. Launch

$$z=aX+bY,\qquad |a|^2+|b|^2=1,\qquad h=2\operatorname{Im}(\bar a b).$$

Every bond current is its value on $w$ times $h$. This follows by expanding $\operatorname{Im}(\bar z_i z_j)$. Every state has the same energy, even the standing waves with $h=0$. As an independent matched control mix the signed Pascal modes at energies 1 and 5 with odd power $p=(E-1)/4$, with a relative minus sign as in the engine's mixture function. This last launch has the same initial expectation of energy but is not a single eigenstate.

| Unit launch | TIME current | Sum of squared bond currents | Density pole | Added energy at g=1 |
|---|---:|---:|---:|---:|
| Vortex + | 0.130285 | 0.036190 | 0.009213 | 0.013855 |
| Vortex − | −0.130285 | 0.036190 | 0.009213 | 0.013855 |
| Standing X | 0 | 0 | 0.009213 | 0.014797 |
| Standing Y | 0 | 0 | 0.009213 | 0.014840 |
| Matched signed | 0 | 0 | 0.043165 | 0.126626 |

These are initial values. The pole column uses the [unit-sum intensity source and matching detector](GRAVITY_POLE.md) on the periodic resolved lattice. A direct amplitude drive has zero lowest-band overlap for every row. Even at equal power and energy the density coefficients differ across families. In particular the squared current cannot be recovered from either energy or this density coefficient alone.

## Squared circulation from directional transmission

Permuting tips 1, 2 and 3 fixes TIME. The projected seed defining $w$ transforms by a third-turn phase under cyclic permutation and by conjugation under exchange of 2 and 3. The real Hamiltonian commutes with both transformations. Thus $X,Y$ span the standard two-dimensional representation of this permutation group. Rotation makes the real columns orthogonal with equal norms. Every invariant Hermitian read restricted to this complex plane is scalar by irreducibility. This applies to the weighted intensity overlap before squaring in the pole calculation.

Run four separate experiments linking a resolved empty neighbour through each port. Let $P_j$ be the power it receives at the same time. This is a Hermitian quadratic read on the initial field by linearity. Port 0 is invariant under all permutations fixing TIME. Port 1 respects exchange of 2 and 3, so its restriction is diagonal in $X,Y$. The other two matrices are rotations of the first by opposite third turns. At unit coupling and time 1,

| Launch | Port 0 | Port 1 | Port 2 | Port 3 |
|---|---:|---:|---:|---:|
| Either vortex | 0.011747 | 0.007242 | 0.007242 | 0.007242 |
| Standing X | 0.011747 | 0.011747 | 0.004989 | 0.004989 |
| Standing Y | 0.011747 | 0.002737 | 0.009494 | 0.009494 |

Let $d=(P_1(X)-P_1(Y))/2$. After removing the common side-port mean, the three reads are $d$ times the projections of $(|a|^2-|b|^2,2\operatorname{Re}(\bar a b))$ along three equally spaced directions. The squared norm of this vector is $1-h^2$. For every observation time in the linear pair,

$$\operatorname{Var}_{j=1,2,3}(P_j)=\frac{d^2}{2}(1-h^2).$$

For $d\ne0$ this measures the **magnitude** of the initial circulation. Its sign remains ambiguous. Averaging over ports loses this distinction. This comparison uses three distinct interfaces tested separately, not a simultaneous three-neighbour run.

## Contact cost selects a shape under a constraint

For contact pair $e=(i,j)$ put $q_e=(|z_i|^2+|z_j|^2)/2$. The optional added energy is $4g\sum_e F(\sqrt{q_e})$, with $F(r)=-\log(1-r)-r-r^2/2$. The summand is strictly convex in $q_e$ on the allowed interval since its derivative is $\sqrt{q_e}/[2(1-\sqrt{q_e})]$. Average the **intensities** over the three rotations fixing TIME. Every tile intensity then equals that of $w$, since averaging the rotated real two-dimensional quadratic form leaves half its trace. Jensen's inequality proves

$$E_g(z)\ge E_g(w) \quad\text{within this unit plane, for }g>0.$$

Equality requires every contact intensity to agree across rotations. The pair at indices 36 and 52 is reflection invariant and has unequal intensities on $X$ and $Y$. The verifier proves the inequality exactly by reducing the unnormalized difference modulo the irreducible eigenvalue polynomial in the vortex study. The three rotated pairs therefore force $|a|=|b|$ and $\operatorname{Re}(\bar a b)=0$. Only the two circular states survive up to global phase.

This is a constrained preparation result. At $g=1$ the nonlinear force on $w$ has norm 0.036130 **outside** the entire linear eigentriplet. The linear stationary vortex consequently leaves the plane. The calculation does not establish relaxation, rest mass, an absolute gravitational charge, or handedness selection.

Run `OPENBLAS_NUM_THREADS=1 python -B vortex_energy.py` for the exact symmetry and contact certificates, comparison of five launches to the live engine, and independent directional checks on 70 complex mixtures at three times.
