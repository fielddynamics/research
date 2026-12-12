# Which proton–neutron interactions can the projected gates carry?

[Figure PDF](shared-gate.pdf) · [Verifier](verify_shared_gate.py) · [Metrics](shared-gate.json) · [Binding](shared-masses.csv) · [Mixed differences](shared-mixed.csv) · [Gaps](shared-gap.csv) · [Gap changes](shared-change.csv) · [Isobars](shared-isobar.csv)

**Two distinct results.** Nested projections force the direct overlap to change only 8 of 526 mixed mass differences. A separate hybrid using the repository's smooth Coulomb and asymmetry costs plus an even-even equal-count bonus reduces mean absolute binding error from 263.66 to 161.50 keV per nucleon. The smooth terms alone reach 162.21. Most of the mass improvement therefore comes from conventional charge physics. The equal-count bonus is an exploratory assumption, and the general shell problem remains open.

![Support of the overlap term and matched comparison](shared-gate.png)

## 1. Overlap theorem for a common order

Use $p=Z/2$ and $q=N/2$ for even inventories. Embed every prefix of the [recursive graph](../../../isobar-contrast/DELTA_POLYNOMIAL.md) in the same edge space by zero extension. Let $P_j$ project orthogonally onto the unsigned incidence kernel on prefix $j$. Define $X_j=\sqrt{2/3}\,P_jv$, $R_j=\|X_j\|^2$, with the same edge drive $v$ on both sides. These assumptions specify one choice of common ordering, polarization and active modes.

**Proposition.** $\langle X_p,X_q\rangle=R_{\min(p,q)}$. In particular the changes $d_j=X_j-X_{j-1}$ are pairwise orthogonal and $\|d_j\|^2=R_j-R_{j-1}$.

**Proof.** Each old kernel vector obeys every new vertex constraint when extended by zeros. Thus for $p\le q$ the ranges are nested and $P_pP_q=P_p$. Taking the inner product gives the first identity. Differencing it in both indices gives the second. The verifier reconstructs all 81 fields by least squares and checks the entire Gram matrix to within $10^{-11}$.

The proposed penalty for a common phase is $T=-C\|X_p-X_q\|^2=-C|R_p-R_q|$, with $C=2.17174554$ MeV from the [earlier trial](../test-01-independent-pairs/ANALYSIS.md). For the usual mixed mass difference,

$$
\delta V_{pn}(B)=\tfrac14[B(Z,N)-B(Z-2,N)-B(Z,N-2)+B(Z-2,N-2)],
$$

the two norm terms cancel. The cross term gives exactly

$$\delta V_{pn}(T)=\frac C2\,\mathbf1_{p=q}(R_p-R_{p-1}).$$

A fixed phase shift multiplies the right side by its cosine. No choice of constant phase or scale can affect the 512 off-diagonal measurements. Six of the 14 diagonal measurements also have zero increment. Applying any scalar function to the overlap alone preserves the diagonal support because it remains a function of the smaller index.

## 2. A bound even for nonlinear interactions

A one-edge extension forces the new edge amplitude to vanish by the constraint at the new vertex. The first three kernels are also zero. On these steps $X_j=X_{j-1}$ exactly. The verifier identifies them by integer edge counts and checks agreement with all computed increments through 80. In particular the first cell after each completed quartet cannot change this field.

For **any** fixed function $H(X_p,X_q)$, its mixed difference is zero when either step leaves its input unchanged. In 300 of the 526 AME2020 rectangles, at least one input is unchanged. Every one has an absolute Paper XIII residual above 0.1 MeV. Summing just these unavoidable errors and dividing by the full count gives

$$\mathrm{MAE}\big[\delta V_{pn}(B_{XIII}+H)\big]\ge 0.30693\ {\rm MeV} \quad\text{(rounded)}.$$

Within $4\le A\le208$ the corresponding floor is 0.33062 MeV from 253 of 451 rectangles. The bound assumes the frozen bulk curve and the two projected inputs only. It permits arbitrary nonlinearities. It does not apply if the model separately reads mass, raw occupancies, discarded modes or a different joint state.

**Tin-132 is a direct test.** The additions to 25 proton pairs and 41 neutron pairs each start a new quartet. The evaluated mixed difference is 0.633746 MeV and the frozen bulk gives 0.008883 MeV. The two projected fields cannot supply any of the missing contribution. The observed neutron-gap change from cadmium-130 to tin-132 at $N=82$ is 1.995612 MeV. The bulk gives 0.002848 MeV. See [the earlier shell comparison](../../../isobar-contrast/WALK_TRANSFER.md).

## 3. Retaining the charge counts

Use the existing [repository charge coefficients](../../../isobar-contrast/ALPHA_ISOBARS.md) $a_a=23.25$ MeV and $a_c=0.0304a_a$. At fixed $A$, write

$$Q(Z)=a_a(A-2Z)^2/A+a_c Z(Z-1)/A^{1/3},\quad k=4a_a/A+a_c/A^{1/3},\quad Z_*=\frac{4a_a+a_c/A^{1/3}}{2k}.$$

Completing the square gives $Q(Z)-Q(Z_*)=k(Z-Z_*)^2$. **Assume** Paper XIII sets the continuous maximum binding at each mass. Then $B_s=B_{XIII}-k(Z-Z_*)^2$. This leaves its maximum fixed, keeps all smooth same-mass differences, and introduces a joint dependence on $Z,N$. The interpretation of the bulk as the maximum is a new modeling choice. No coefficient was fitted.

Two alternatives probe the pairing mechanism.

* Normalize each nonzero last increment $d_j$ to unit length and assign zero to an absent one. Orthogonality makes their overlap a contact at $p=q$ only where the mode exists. Adding $C$ times this overlap to $B_s$ gives the filtered contact.
* In the raw count basis the last pair has unit vector $e_j$ even on a step invisible to the projection. Taking $\langle e_p,e_q\rangle$ gives $B_h=B_s+C\,\mathbf1_{Z=N\ {\rm even}}$. This is an assumed extra binding for matched pairs, related to the familiar excess binding near $N=Z$. Neither the energy scale of that contact nor its restriction to even counts follows from the projection theorem. The direct projection study uses only even-even nuclei. For all other nuclei the hybrid retains $B_s$ unchanged.

The same contact is also added to the fixed liquid-drop comparison. Further controls in the tables use $-C|p-q|$ on the bulk, $T$ on the smooth curve, and a continuous count cost $Q(Z)+C|Z-A/2|$ measured from its minimum at $\min(A/2,Z_*+C/(2k))$.

## 4. How much improves?

These are descriptive comparisons on [the original benchmark](../test-01-independent-pairs/ANALYSIS.md). The hybrid and controls were explored after reviewing the same AME2020 data. There was no blind holdout or propagation of mass uncertainties. The 2,548-nucleus selection includes 379 model extrapolations outside the paper's stated range. The matched samples require all relevant nuclei within that range and in both published model tables.

| Model | Full binding MAE, keV per nucleon | Matched binding MAE, keV per nucleon | Full gap MAE, MeV | Matched gap MAE, MeV |
|---|---:|---:|---:|---:|
| Number of observations | 2,548 | 2,081 | 551 | 456 |
| Paper XIII | 263.66 | 163.40 | 1.457 | 1.399 |
| Shared projection | even-even only | even-even only | 4.097 | 4.050 |
| Smooth correction | 162.21 | 94.42 | 0.824 | 0.735 |
| Smooth + filtered contact | even-even only | even-even only | 0.773 | 0.687 |
| Smooth + raw pair contact | 161.50 | 93.93 | 0.749 | 0.676 |
| Liquid drop | 85.05 | 55.64 | 0.828 | 0.747 |
| Liquid drop + raw pair contact | 85.16 | 56.04 | 0.755 | 0.691 |
| FRDM2012 | — | 6.69 | — | 0.419 |
| HFB-14 | — | 7.91 | — | 0.412 |

The hybrid's mean absolute percentage error is 2.700% overall and 1.168% on matched masses. On the original 81 nuclides scored against AME2020, binding MAE changes from 122.00 to 112.33 keV per nucleon. Across 530 even-even isobar steps the smooth and hybrid MAEs are 1.952 and 1.941 MeV. The shared projection gives 11.547 MeV. For the 526 mixed differences the hybrid scores 0.160 MeV, compared with 0.146 MeV for liquid drop with the same bonus.

**Where the gap gain occurs.** Write $D=2B(Z,N)-B(Z,N-2)-B(Z,N+2)$. Only 49 of the 551 triplets touch the equal-count line. The raw contact improves 32 and worsens 17. The other 502 are unchanged. Oxygen-16 moves from 11.508 to 15.851 MeV against 16.699. Tin-132 stays at 0.717 against 6.527. On the 42 conventional magic-neutron centers the hybrid MAE is still 2.653 MeV.

**Sensitivity.** Against liquid drop with the identical bonus, the hybrid leads by just 0.0056 MeV on all gaps. Omitting xenon reverses that ordering by 0.0002 MeV. On the 456 matched gaps, removing any single element leaves an advantage between 0.0086 and 0.0191 MeV. These omissions are sensitivity checks. Adjacent differences share masses.

The next mechanism must distinguish the first pair after closure. A direct test is to retain the vertex occupation discarded by the equal-end projection and predict the gap change $D(Z,N)-D(Z-2,N)$ at fixed neutron count away from $N=Z$. The table includes all 474 such changes, of which 426 avoid the equal-count line.

## Reproduce

Run **python ../test-01-independent-pairs/verify_isotope_benchmark.py** and **python verify_shared_gate.py --plot** from this directory. NumPy suffices for the tables. Matplotlib produces the figure. The scripts check the source digests, reproduce the projected weights by different matrix methods, and compare all 551 baseline gap targets. The [sources](../data/SOURCES.md) describe the table conventions.
