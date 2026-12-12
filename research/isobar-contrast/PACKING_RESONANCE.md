# Nuclear shell counts and four-cell resonance

[Python](verify_packing_resonance.py) · [Per-count results](packing-resonance.json) · [Figure PDF](packing-resonance.pdf) · [Previous direct links](TETRAHEDRAL_DRIVE.md)

Two questions motivated the gear analogy. How many states are available after a change of scale? How much of a synchronized input remains in a common frequency group when all internal coordinates participate? The first question concerns counting. The second concerns time evolution. No physical conversion between those ratios is assumed here.

![Counts and spectral concentrations](packing-resonance.png)

## 1. Two ways to double the layer scale

Let $T(n)=\binom{n+2}3$ count nonnegative triples $(x,y,z)$ with $x+y+z<n$. This is a filled tetrahedron. For an explicit Sierpiński comparison, count only triples with no binary carries, meaning at most one of $x,y,z$ has a 1 at any given bit. At each bit the four choices are no step, or a step on one of three axes. This implements four half-size copies at dyadic sizes. Truncation by $x+y+z<n$ specifies how intermediate layers are visited. Other walks are possible.

Write $S(n)$ for the restricted count. On the layer $x+y+z=j$, each 1 in $j$ goes to one of three axes independently. Therefore

$$S(n)=\sum_{j=0}^{n-1}3^{\operatorname{popcount}(j)},\qquad S(2m)=4S(m).$$

The filled tetrahedron has an extra term. Write each coordinate as twice an integer plus one bit. Among the eight low-bit triples, four have sum zero or one and four have sum two or three. This gives the exact doubling rule

$$\boxed{T(2m)=4T(m)+4T(m-1)}.$$

The second term counts configurations that cross the binary boundary. The corresponding odd sizes obey $T(2m+1)=T(m+1)+6T(m)+T(m-1)$ and $S(2m+1)=S(m+1)+3S(m)$. The verifier checks all four recurrences through $m=128$.

**First divergence.** At $n=3$, the three edge midpoints $(1,1,0),(1,0,1),(0,1,1)$ require a carry. Keeping them gives ten sites and 20 states. Excluding them gives seven sites and 14 states. The counts support retaining some configurations crossing child boundaries. They do not decide which physical degrees of freedom live at those sites.

## 2. All seven conventional closures

Use the gate from [Papers XI and XIII as summarized in the repository](../../GFD_COLES_NOTES.md#L1019) and the [previous shell count](SIERPINSKI_COUNTS.md). Count one species at a time, protons or neutrons. The factor two counts two states per site. Oxygen-16 has $Z=N=8$, so the comparison for each species is with 8.

$$
M(n)=2\left[T(n)-\mathbf1_{n\ge4}\binom n2\right].
$$

| Layer | Filled $2T$ | Strict $2S$ | Gated $M$ | Added states at gate rule |
|---:|---:|---:|---:|---:|
| 1 | 2 | 2 | 2 | 2 |
| 2 | 8 | 8 | 8 | 6 |
| 3 | 20 | 14 | 20 | 12 |
| 4 | 40 | 32 | 28 | 8 |
| 5 | 70 | 38 | 50 | 22 |
| 6 | 112 | 56 | 82 | 32 |
| 7 | 168 | 74 | 126 | 44 |
| 8 | 240 | 128 | 184 | 58 |

The last row is an extrapolation. The standard seven counts served as the historical targets of the gate rule. At $n\ge4$ there is an equivalent construction,

$$\boxed{M(n)=2T(n-1)+2n}.$$

The newest triangular layer has $n(n+1)/2$ sites. Removing $n(n-1)/2$ leaves exactly one edge's worth of sites. The verifier implements one possible selection by keeping $z=0$ on that layer. The counts do not select a particular edge. They also have a familiar shell-model interpretation. A filled three-dimensional oscillator core through oscillator quantum number $n-2$ contains $2T(n-1)$ states. The next aligned orbital with $\ell=n-1$ and $j=\ell+1/2$ contains $2j+1=2n$. This gives identical totals without deriving which orbital comes first or why the gate turns on at four. See [Mayer on spin–orbit coupling](https://doi.org/10.1103/PhysRev.75.1969).

## 3. A check on the measured mass surface

Use the [551 AME2020 gap estimates](loading-gaps.csv) from the [loading study](LOADING_SCALE.md). At fixed even $Z$, count a local peak if $D(Z,N)=2B(Z,N)-B(Z,N-2)-B(Z,N+2)$ strictly exceeds both $D(Z,N-2)$ and $D(Z,N+2)$. Require both comparisons, so a test uses five evaluated masses. The last column reports the median of $D(Z,N)-[D(Z,N-2)+D(Z,N+2)]/2$ across eligible elements. A positive median alone does not guarantee a strict peak.

| Neutrons | Peaks / eligible | Median excess (MeV) |
|---:|---:|---:|
| 2 | No complete neighborhood | — |
| 8 | 1/3 | −1.304 |
| 20 | 2/5 | 1.249 |
| 28 | 4/5 | 3.290 |
| 50 | 8/8 | 3.621 |
| 82 | 9/9 | 3.495 |
| 126 | 5/5 | 2.830 |

At $N=8$ the one local peak is oxygen. The sampled Be and C chains fail this particular test. Through $N=128$, the gated counts give 29/35, the filled tetrahedron 7/26 and the strict mask 9/38. Applying the edge selection to the strict mask gives 8/39. The [JSON](packing-resonance.json) lists every tested neutron count, eligible sample size and peak proton counts. Different rules select different neighborhoods. The observations share masses and the established magic numbers motivated the gated sequence. These descriptive fractions are not independent validation of geometry.

## 4. A synchronized rotation that survives internal motion

Use the [previous direct interaction graph](TETRAHEDRAL_DRIVE.md). For $r=2,3,4$ cells, form the full $36r$-dimensional Hermitian operator $H_r=I_r\otimes H-K$. Initially each cell receives the circular profile from the lowest isolated polar triplet with the same handedness and phase in its local frame. Use unit total norm. All internal coordinates evolve freely after initialization. This is a conservative linear system. No dissipation, phase attraction, fitted rate or separate impedance correction enters the evolution.

For each distinct eigenvalue $\lambda$, let $P_\lambda$ include the entire degenerate eigenspace. The input weight is $w_\lambda=\|P_\lambda x\|^2$. The largest weight answers how closely the prepared state follows one common frequency. It is independent of the choice of eigenvectors inside a degenerate space.

| Coupled cells | Largest weight, full | Largest weight, filtered |
|---|---:|---:|
| 2 | 49.999% | 55.556% |
| 3 | 80.066% | 80.472% |
| 4 | 98.675% | 99.286% |
| 4 with opposite chamber matching | 49.357% | 49.672% |

The first three rows use the same A-to-A matching on every link. In the last row the lower-index cell uses A and the higher-index cell uses B on each edge, losing the same permutation symmetry. The control changes both the orientation and the symmetry. The large concentration therefore depends on the graph. A dominant weight does not imply the other frequencies have integer ratios.

**Continuous check.** For fixed handedness choices, let $F$ contain the four unit input profiles as columns. At any frequency and for any complex weights with $a^\dagger a=1$,
$$\|P_\lambda Fa\|^2\le\|P_\lambda F\|_2^2.$$
Compute this bound for every frequency and all 16 handedness choices. For the full same-chamber network, the ceilings for splits 4+0, 3+1 and 2+2 are respectively 98.675%, 86.343% and 92.067%. Equal-phase co-rotation attains the overall bound to numerical precision. The filtered values are 99.286%, 86.926% and 92.689%. An independent check of 432 discrete inputs per network uses three phases per relative angle. Allowing both polarizations at once in the same cell broadens the input class and slightly raises the full bound to 98.677%.

**Exact time-domain consequence.** For $w=\max w_\lambda>1/2$, the triangle inequality gives

$$|\langle x,e^{-itH_r}x\rangle|^2
=\left|\sum_\lambda w_\lambda e^{-it\lambda}\right|^2\ge(2w-1)^2.$$

For the symmetric quartet the lower bounds on squared overlap with the initial state are **94.77%** and **97.16%** for all times, using the computed weights. These are model overlaps, not probabilities for oxygen to survive decay.

**What symmetry fixes.** The simultaneous half-turns of the tetrahedron and all local frames act on the prepared quartet with eigenvalue one. A cyclic permutation of the three axes acts by a nontrivial cube root of unity. The verifier checks the matrices and their commutators with $H_4$. Since time evolution commutes with the rotations, the same transformation laws persist. Half-turns act transitively on the four cells, so their squared norms stay equal. The sum of the four polar Origin vectors must be invariant under every half-turn, which forces it to vanish. The four scalar Origins must be equal by the same argument and vanish by the cyclic phase. These statements hold even when the internal profiles change. A spatial rotation through 120° gives a phase constraint. It does not set a 3-to-1 temporal frequency ratio.

## 5. What remains to connect

The spectral mean $\sum_\lambda\lambda w_\lambda=\langle x,H_rx\rangle$ is conserved. In the earlier helium-only conversion, the four-cell full-interface mean still corresponds to 6.676 MeV of release. Selecting only the strongest line would give 7.521 MeV, but closed evolution does not perform that selection. Neither value supplies the measured 14.437 MeV extra binding. The new result concerns coherence and cancellation.

A discriminating extension would assign the three extra midpoint states at the third layer to explicit shared modes and test whether they survive when four-cell groups couple. The model would then have to explain the loss of six sites at layer four without inserting the shell list. Until that connection is derived, the gate and the rotating network remain distinct mathematical results.

## Reproduce

Run **python verify_packing_resonance.py --plot** in this directory with NumPy, SciPy, SymPy and Matplotlib. The script regenerates the JSON and both figures. The mass comparison uses the previously exported gap table. Eigenvalues within a group differ by less than $10^{-10}$ in these runs. Independent groups are split at gaps greater than $10^{-8}$ in model units.
