# Test 30 · What changes when a neighbor receives one more nucleon?

[Protocol](TASK.md) · [Calculation](verify_neighbors.py) · [Neighbor rows](neighbors.csv) · [Mixed differences](mixed.csv) · [Same-mass comparisons](flanks.csv) · [Slope changes](slope.csv) · [Additional coverage](coverage.csv) · [Results](results.json)

## Question and first observation

In the proposed [Stage X mechanism](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/BOUND_FIELD_CAPTURE.md), an incoming field passes through the Field Origin into TetB. If the retained configuration changes how the next input binds, one can ask how much an extra neutron changes the binding gained from a proton. Use positive ground-state binding $B(Z,N)$ from the lab's [AME2020 extraction](../data/SOURCES.md), in MeV. These differences compare final states. They establish no trajectory, transfer rate, or permanent field retention.

For step $h$ the forward rectangle is

$$M_h=B(Z+h,N+h)-B(Z,N+h)-B(Z+h,N)+B(Z,N).$$

It is also the change in the neutron increment after increasing the proton count. A single binding function guarantees this identity. It does not imply that the two physical processes have equal kinetics.

| Start | Step | Proton increment first | Proton increment after neutrons | Difference | Test 02 difference |
|---|---:|---:|---:|---:|---:|
| O-16 | 1 | 0.600268 | 5.607095 | 5.006827 | 5.063696 |
| Zn-64 | 1 | 3.942439 | 5.100676 | 1.158237 | 0.783661 |
| O-16 | 2 | 4.523323 | 20.837058 | 16.313735 | 15.281051 |
| Zn-64 | 2 | 10.180965 | 12.657512 | 2.476547 | 3.090178 |

The first row compares O-16 → F-17 with O-17 → F-18. The second compares Zn-64 → Ga-65 with Zn-65 → Ga-66. Atomic mass increments cancel exactly around each rectangle. At step 1, the independent-error estimates for the two measured differences are 0.000525 and 0.001628 MeV. Ordinary nuclear pairing, asymmetry, Coulomb forces and shell effects contribute to these numbers. The Test 02 baseline already accounts for much of the oxygen result.

## Holding the total count fixed

Use a central rectangle to put both proton and neutron changes on the same footing. In the numerator each sign denotes a displacement of $h$ in that coordinate.

$$X_h[B]=\frac{B_{++}+B_{--}-B_{+-}-B_{-+}}{4h^2}.$$

This measures a mixed difference per proton-neutron pair. The center itself cancels. It equals the difference of the exchange gap and the joint-addition gap divided by $4h^2$. For $h=2$ the latter is the alpha separation gap in [Test 29](../test-29-recursive-packing/). For $h=1$ an even-even center samples odd-odd neighbors, while $h=2$ samples even-even neighbors. A width change can therefore reveal pairing.

Subtract the charge contribution $V$ of [Test 02](../test-02-shared-gates/) and call the remainder $Y_h=X_h[B-V]$. Here $V$ is minus the loss from the maximum of the fixed-A charge curve using asymmetry coefficient 23.25 and Coulomb coefficient 0.7068. The special equal-inventory bonus is kept separate. The primary choice lets us examine a possible effect of the bonus itself.

Any additive $u(Z)+v(N)$ vanishes under $X_h$. A term $g(A)$ leaves exactly

$$\frac{g(A+2h)+g(A-2h)-2g(A)}{4h^2}.$$

At a common $A$ even this term cancels when two $Y_h$ values are subtracted. This eliminates the entire bulk curve, its zinc reference, and any scalar function of the Stage X input $x=A^2$. A shared origin whose binding contribution depends solely on total inventory cannot account for a difference left after this operation. A different charge law could.

| Center | $X_1$ | $X_2$ | $Y_1$ | $Y_2$ |
|---|---:|---:|---:|---:|
| C-16 | 1.504688 | 1.489763 | −1.337047 | −1.342564 |
| O-16 | 3.155640 | 2.795178 | +0.118606 | −0.241867 |
| Fe-64 | 0.537756 | 0.602082 | −0.233694 | −0.169289 |
| Ni-64 | 0.616457 | 0.652922 | −0.170847 | −0.134346 |
| Zn-64 | 0.563507 | 0.627344 | −0.233816 | −0.169970 |

## The apparent reflection about nickel

At A = 64, Fe and Zn have two fewer and two more protons than Ni. After the charge subtraction, zinc minus iron is −0.122 and −0.681 keV per pair at steps 1 and 2. **Their closeness is unresolved at that precision.** Upper bounds on the standard deviation from the tabulated mass marginals are 11.911 and 19.375 keV. Co-64 and Cr-64 contribute strongly. Errors are combined on the original masses before taking absolute values. The bound accommodates unknown experimental covariance and excludes model uncertainty.

Nickel above the midpoint of these two neighbors is a more resolvable feature. The offsets are +62.908 and +35.283 keV per pair with marginal standard-deviation bounds 10.761 and 10.332 keV. Even the raw offsets before charge subtraction are +65.826 and +38.209 keV.

The interpretation depends on the assumed reference. Switching to the Test 03 conventional charge coefficients gives the same qualitative result. Independent ±1% changes in the primary coefficients keep both flank differences below 1 keV. Subtracting the Test 02 equal-even bonus as well shifts the step-2 zinc minus iron difference to +135.054 keV and the nickel offset to −32.584 keV. Its cause is algebraic. One corner in the zinc rectangle is Ge-64, which receives the full bonus. That bonus alone changes the signed contrast by $C/16$. The step-1 comparison does not contain such a corner. No interpretation should rely solely on the step-2 match.

## Wider check

The pilot observation preceded this descriptive comparison. Of 462 and 400 eligible even-even centers at the two widths, 377 have both. There are 152 complete triplets centered on an even-even nucleus with the same-A flanks at $Z\pm2$ also measured at both widths. Rank by the larger absolute flank difference across the two widths. Ni-64 ranks first and is the only central-value result below 1 keV on both measures. The median is 74.554 keV. On raw values 19 triplets do better. After the equal-even bonus is removed 120 do better.

Only one complete triplet in the sample is centered on nickel. In an additional coverage check that permits odd neutron counts, one available width, and only the outer centers, the Fe/Zn step-1 differences at A = 61 to 66 are +243, −124, +57, −0.12, +93 and +235 keV. The second width also exists at 63 and differs by +52.75 keV. The oxygen-centered carbon/neon comparison lacks a complete A = 16 pair of flanks, so the C-16/O-16 comparison above is one-sided. Overlap, selection and measurement uncertainty prevent a discovery claim from the ranking.

## Conditional shape of a gate

If the residual depends locally on $A$ as a cubic background plus $-\lambda|A-A_*|$, the cubic contributes the same $X$ at either width at $A_*$ and the corner contributes $-\lambda/h$. Hence $\lambda=2(Y_2-Y_1)$. Applied to the data at O-16 and Zn-64, this gives −0.721 and +0.128 MeV per nucleon. The fixed Paper XIII bulk curve gives +0.0014 and +0.451 respectively. These are effective shape diagnostics conditional on the background, not measured gate energies. The disagreement between nuclei at the same A and the parity change between widths limit the scalar interpretation.

Run **python verify_neighbors.py** here. The script checks the path identity, mass signs, cancellation of all row, column and same-A offsets, and the equivalence of the two gap definitions.
