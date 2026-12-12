# Test 43 · A sharp step can be very small

[Task](TASK.md) · [One-page summary](four-neighbors.pdf) · [Python](verify_tilt.py) · [Bounds](bounds.json) · [Angle sensitivity](angles.csv) · [Finite windows](windows.csv) · [Mass comparison](comparison.csv)

## Hypothesis

Let every neighbor start with an independent complex three-component winding input. This includes unequal powers, all relative phases and arbitrary orientations in the published winding family. Keep the receiver empty and the [five-cell linear dynamics](../test-41-tetrahedral-star/) autonomous at unit hopping. Can the four layer intensities averaged over time reproduce both the shape and relative size of the nuclear step?

## Conditional theorem

Write $a,b,c,d$ for the four mean intensities on successive layers. The eight-tip total is $C=a+3b+3c+d$. Let $J=(c+d-a-b)/2$, $u=b-a$, $v=d-c$ and $S=J^2/(J^2+(u^2+v^2)/2)$. A constant signal has no step. The relative step size is $8|J|/C$, since $C/8$ is the tip-weighted mean. These definitions distinguish the size of a step from the fraction of variation that it explains.

For the **full interface**, $S\ge 0.9995$ and $C>0$ imply $8|J|/C<0.03$. For the filtered interface $S\le 1/2$ for all nonconstant profiles.

### Proof

Using the exact [Test 42 quadratic forms](../test-42-neighbor-phases/), the script verifies two inequalities over all 12 complex inputs by rational positive semidefinite elimination.

$$8J-3.234u-3.166v\le 0.024C,$$

$$-8J-3.914u-4.086v\le 0.029C.$$

The multipliers came from numerical exploration, then were rounded and checked exactly. They are bounds, not energy parameters. At an exact step both within-pair terms vanish. At $S\ge1999/2000$,

$$\sqrt{u^2+v^2}\le \sqrt{2/1999}|J|<0.032|J|.$$

Both multiplier vectors have length below 5.8. Cauchy–Schwarz therefore gives $(8-5.8\cdot0.032)|J|\le0.029C$, proving the claim. The full-interface core total has rank seven and is less than 0.06 for unit input power. For the filtered kernel the matrices $u+v\pm2J$ are positive semidefinite, giving the same bound as in Test 42 even without the common polarization constraint.

## Prepared example and robustness

After exploring orientations, we chose phases $(+,+,-,-)$ in the Test 42 port order. Start with the real orthonormal directions $a_0=(2,-1,-1)/\sqrt6$, $b_0=(0,1,-1)/\sqrt2$ and $c_0=(1,1,1)/\sqrt3$. Each source at $s$ has polarization proportional to $\mathrm{diag}(s)(a_0\cos\theta+c_0\sin\theta+i b_0)$. Each has one quarter of the initial power. With angles two and three zero, solving the two within-pair equalities numerically gave angles one and four of −9.3961765° and −0.9083786°.

The full-interface mean intensities are approximately $(0.0007770353,0.0007770353,0.0007768301,0.0007768301)$. The score rounds to 100%, but the relative jump is only **−0.0264%**. Raising the first angle by 0.1° drops the score to 23.6%. Over the first 8 dimensionless units the score of the finite-window average is about 0.0000015. At 8,000 it is about 0.695. These are selected windows, with no established time calibration. This is a constructed mean profile. A closed, linear, norm-preserving evolution cannot attract different initial states to one common state.

## Binding check

For a specific conversion test assume each **total** binding increment equals a positive scale times the corresponding layer intensity. Add the tabulated helium binding back to the [Test 34 gains](../test-34-four-gains/) to form the total increments. This preserves $J$ and $S$ and sets the reference for the relative step. The same scale cancels from numerator and denominator, even if selected separately for each sequence.

| End | Shape | J in MeV | Tip-weighted mean increment in MeV | Signed relative step |
|---|---:|---:|---:|---:|
| O-16 | 99.953% | +7.3102 | 31.9189 | +22.90% |
| Ge-64 | 99.965% | −5.3392 | 33.6179 | −15.88% |
| Zn-64 | 72.688% | −3.3587 | 35.1729 | −9.55% |

The central-value oxygen and germanium profiles violate the conditional bound. Zinc lies outside its high-score premise. These are exploratory cases from an overlapping mass sample. A separate bulk binding contribution, a different energy observable, different initial states, exterior lattice couplings or nonlinear dynamics require other tests. The result does not establish a spatial arrangement of alpha particles or a mechanism of permanent capture.

Run **python verify_tilt.py --plot** after Tests 03, 34, 41 and 42.
