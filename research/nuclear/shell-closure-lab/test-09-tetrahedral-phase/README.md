# Test 09 · Does tetrahedral rotation explain the two sides of tin?

**Completed · Geometric derivation and conditional bound. Both empirical criteria failed.**

[Analysis plan](PROTOCOL.md) · [PDF](tetrahedral-phase.pdf) · [Verifier](verify_tetrahedral_phase.py) · [Rotations](rotations.csv) · [Corners](corners.csv) · [Comparisons](differences.csv) · [Results](results.json)

## Hypothesis

The 110.885° necessary phase difference in [Test 08](../test-08-exchange-bound/) is numerically close to the spatial angle between tetrahedral axes. We ask what phases the actual rotation group supplies and whether a shell-index phase explains the four tin mass contrasts. Tin informed the question. The rule and scoring criteria were recorded before scoring, with no new fit.

## Method

### Geometry fixes a rotation character

Use the [repository frames](../../../isobar-contrast/TETRAHEDRAL_DRIVE.md). The four sign triples $s_i$ have entries $\pm1$ and product $+1$. Set $n_i=s_i/\sqrt3$, $u_i=(s_{ix},-s_{iy},0)/\sqrt2$, and $h_i=(u_i+i n_i\times u_i)/\sqrt2$. Distinct axes obey $n_i\cdot n_j=-1/3$, giving **109.471°**. That angle concerns directions in space.

For the equal-handed circular vectors, $h_i^\dagger h_j=-1/3$ for distinct indices. This negative real overlap has phase $\pi$ in these frames. It is a third quantity, separate from the rotation phase. For a proper rotation $R$, $Rh_i=\chi(R)h_{R i}$. The three coordinate half-turns preserve the frames exactly. A cyclic coordinate permutation fixes the first axis and turns its tangent plane by $120°$, giving $\chi=e^{\pm2\pi i/3}$. Its powers and the half-turns generate the 12 proper rotations. The verifier finds four of each character $1,\omega,\omega^2$. Changing handedness conjugates the characters. This is a discrete geometric action, with no restriction on phases from unspecified time evolution.

A common phase of all four ports cancels. **The additional hypothesis** is that each successive shell advances the occupied amplitude by one turn relative to an invariant empty amplitude. With shell index $j=1,2,\ldots$, use $\phi_j=2\pi(j-1)/3$. Thus the proton hole, proton particle, neutron hole and neutron particle at tin receive $120°,240°,240°,0°$. The shell-index map and initial reference are assumptions.

### Predict the shared response

Take a product of the two Test 08 states, $z=\psi(f,\phi_j)\otimes\psi(g,\phi_k)$ with $\psi=(\sqrt{1-f},e^{i\phi}\sqrt f)$. Map its four components to the four ports. Define $P_0=\mathbf1\mathbf1^T/4$. The Gram matrix is $4(I-P_0)/3$, so the squared central response normalized by its maximum is

$$w=\tfrac34\|\sum_i z_i h_i\|^2=1-s(f,\phi_j)s(g,\phi_k),\qquad s(f,\phi)=\tfrac12+\sqrt{f(1-f)}\cos\phi.$$

The shared term adds $CHw$ to the separate Test 03 shell model using [Test 07's scale and contrasts](../test-07-particle-hole/). Here $H=uv/(u+v)$ for loads $u=Lf(1-f)$ and $v$ defined analogously. It is zero at closure. Reversing both rotations leaves the response unchanged. Averaging over independent phases gives $w=3/4$.

## Observations

[The overlap test](../test-08-exchange-bound/) requires a value at most 0.834631 at the central masses. Using 109.471° as a cap gives a minimum of 0.837426, narrowly missing it. The third turn gives 0.817305 and clears this necessary condition. Raising the Cd-132 mass excess by 60.068 keV, its reported uncertainty, permits both values. Lowering it by the same amount requires a normalized weight above one.

![Tin residuals and invariant bounds](tetrahedral-phase.png)

| Tin residual (MeV) | Required | Third turn | Error |
|---|---:|---:|---:|
| Cd side, N = 80 | 0.9562 | 0.8670 | −0.0892 |
| Cd side, N = 84 | 1.0056 | 0.7561 | −0.2495 |
| Te side, N = 80 | 0.6373 | 0.8718 | +0.2345 |
| Te side, N = 84 | 0.4683 | 0.7515 | +0.2832 |

| Rule | Tin MAE (MeV) | 415 transfer changes | 346 matched changes |
|---|---:|---:|---:|
| Third turn, either direction | 0.21411 | 0.28700 | 0.27398 |
| Start one turn later | 0.19820 | 0.28587 | 0.27227 |
| Start two turns later | 0.30048 | 0.28365 | 0.26939 |
| Locked at zero phase | 0.32421 | 0.28930 | 0.27733 |
| Constant three-quarter weight | 0.21999 | 0.28467 | 0.27082 |
| Test 07 directional | 0.20099 | 0.28819 | 0.27415 |
| No sharing | 0.76683 | 0.28759 | 0.28263 |
| Smooth charge only | 0.76683 | 0.28759 | 0.28263 |
| Liquid drop with equal-count bonus | — | 0.20855 | 0.20258 |
| FRDM2012 | — | — | 0.32353 |
| HFB-14 | — | — | 0.37577 |

The 415 changes exclude all nine development masses and all stencils touching equal inventories. Matched cases also require both mass tables and full in-range coverage. The starting offset that helps tin differs from the one that helps the transfer score. Neither replaces the prespecified rule. At lead-208 the two opposite corners require −0.824 and −0.676 MeV. The rule gives +0.873 and +0.517 MeV. The sign failure is unavoidable for a nonnegative gain on this baseline. Lead's upper neighbors exceed the paper's mass range.

## Findings · A bound for arbitrary phases

Assume a single Hermitian quadratic readout $0\le E\le I$ invariant under the proper permutations of the four ports. Transitivity on ordered distinct pairs forces all diagonal entries to agree and all off-diagonal entries to agree. Consequently $E=aP_0+b(I-P_0)$ with $0\le a,b\le1$. Its output is $w=a st+b(1-st)$, where $s,t$ are the proton and neutron projection fractions above.

At fixed neutron count assume the neutron state is the same on both sides. Let $L$ denote the Cd side and $R$ the Te side. Their proton fractions are $10/11,1/16$. For **any** phases,

$$\rho=\frac{1/2-\sqrt{10}/11}{1/2+\sqrt{15}/16}=0.286392,\qquad s_L\ge\rho s_R,\quad 1-s_L\ge\rho(1-s_R).$$

Multiplying the first inequality by $t$ preserves it. The second implies $1-s_Lt\ge\rho(1-s_Rt)$ by writing $1-st=(1-t)+t(1-s)$. Apply these to the two nonnegative terms in $1-w$ to obtain

$$\boxed{w_L\le 1-\rho(1-w_R)}.$$

| Neutrons | Required left weight | Limit at required right weight | Excess | Independent uncertainty | Upper bound on standard deviation |
|---|---:|---:|---:|---:|---:|
| 80 | 0.95394 | 0.89289 | 0.06105 | 0.02332 | 0.03323 |
| 84 | 0.99443 | 0.84417 | 0.15026 | 0.06344 | 0.08656 |

The excess combines both sides. The verifier sums coefficients of each shared mass before propagating [reported uncertainties](../data/ame2020-tin-uncertainties.csv). The upper bound allows arbitrary correlations. The N = 80 contrast excludes Cd-132. For N = 84 the excess remains 0.09086 when the Cd-132 mass excess increases by one reported uncertainty. Even allowing the predicted right weight to move, the inequality bounds the four-corner MAE below by **0.05329 MeV** at the central values. For each column multiply its positive excess by the smaller of the left energy scale and the right scale divided by $\rho$, sum the two terms and divide by four.

## Summary

The geometry supplies third turns. The assignment to shells fails both planned tests. Under separate product inputs and a common tetrahedrally invariant bounded readout, **changing phase alone cannot reproduce the four central values**. This conditional result leaves open joint states, a distinguished port, a different energy normalization or a changed baseline. The masses were used in earlier studies and no significance claim follows.

## Reproduction

From the lab root run **python test-09-tetrahedral-phase/verify_tetrahedral_phase.py --plot** after the preceding tests. The script checks every proper rotation, direct and reduced responses on 663 even-even masses, 20 rectangles, 1,551 differences and both uncertainty calculations.
