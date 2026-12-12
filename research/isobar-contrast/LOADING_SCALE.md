# Can the binding walk set the load of a chamber pulse?

[Python](verify_loading_scale.py) · [Results](loading-scale.json) · [All 256 counts](loading-scan.csv) · [551 gaps](loading-gaps.csv) · [Figure PDF](loading-scale.pdf)

**Result.** The synchronized pulse has energy $-2\mathcal N$ in the native Hamiltonian convention. The nuclear papers do not fix the MeV value of one unit of that Hamiltonian. Using Paper XI's constant as a trial conversion gives growth at integer mass counts 2 and 4 only. The count-4 result is sensitive to the zinc anchor. A separate check of the three previously reported growth bands rules out matching all seven shell counts with a single multiplicative rescaling.

![The first two growth flags and same-mass differences in measured gaps](loading-scale.png)

## 1. What the equations determine

Use the [Stage VII pulse](GATE_PULSES.md) with uniform corners within each of three outer faces, phases 120° apart, all other coordinates zero and $\mathcal N=\|\psi\|^2$. The three lateral corners on each face have pairwise hopping −1. Their uniform vector has eigenvalue −2 under this restricted block. Initially the local centers are zero and the interchamber overlap vanishes. The nonlinear term in the [native energy](../hadamard-null-cone-vortex-flywheel/closure-audit/stage_vii.py) vanishes as well. Conservation gives

$$H_{\rm VII}=-2\mathcal N.$$

If this energy relative to the chosen zero represents total binding and the scale is $E_*$ MeV per model energy unit, the conversion is

$$\mathcal N(A)=\frac{B(A)}{2E_*}.$$

Both the reference and $E_*$ need physical justification. Adding $\lambda\|\psi\|^2$ to the classical Hamiltonian generates only a common phase rotation in this closed system. It changes the numerical energy assigned to the pulse by $\lambda\mathcal N$. Thus the gate evolution alone cannot fix that reference. The pulse's overlap is zero, so the nonlinear gain cannot serve as a nonzero binding calibration on this branch.

[Paper XI](../../papers/11-nuclear-shells-tetrahedral-packing/letter.tex) fixes $C=17m_ec^2/4=2.17174554$ MeV **per polynomial increment**. At the [Paper XIII](../../papers/13-nuclear-binding-bidirectional-sst/letter.tex) walk argument the signed XI read is $e_i=4C(2\mu_i-1)$, where

$$\mu_i=1-\frac{2}{1+\sqrt{1+4i^2}},\quad \Sigma_k=\sum_{i=1}^k\mu_i,\quad
W_k=\frac{\Sigma_k/k}{\Sigma_{64}/64}=\frac{4C+\bar e_k}{4C+\bar e_{64}}.$$

The scale $C$ cancels out of $W_k$. With $\beta=8.756$ MeV per nucleon, $\Sigma_{64}=59.92782891$, and $d=W_{128}-1$, the paper's reflected envelope is

$$B(k)=\beta k\min\{W_k,\ 2-W_k,\ 2-1.5d-W_{k-64},\ 2-2.25d-W_{k-128}\}.$$

Omit terms whose walk index is nonpositive. For $k\le64$ this reduces to $64\beta\Sigma_k/\Sigma_{64}$. The input $\beta$ is the paper's published calibration. No shell position enters the test conversions. Identifying $E_*=C$ is an additional hypothesis. No equation examined equates one polynomial increment with one Stage VII Hamiltonian unit.

## 2. Test without tuning to shell counts

The code integrates the six-dimensional real Floquet equation from [the pulse calculation](verify_gate_pulses.py) for every integer $k=1,\ldots,256$, including loads outside the earlier 0–8 scan. It flags a spectral radius above 1.00001 to avoid numerical splitting of unit multipliers. Repeating at tighter tolerance gives the same integer flags. These flags mean linear growth of a small perturbation. They do not give a decay probability or say whether a shell should close on entry or exit.

| Trial load, default gain parameter $\tau=1$ | Flagged integer counts |
|---|---|
| $B(k)/(2C)$, total binding | 2, 4 |
| $B(k)/(2Ck)$, per particle | None |
| $\Sigma_k$, one unit per saturated walk step | 8, 21, 39, 62 |
| $\Sigma_k/\Sigma_{64}$, completed walk at unit norm | 131–134 |
| $B(k)/B(64)$, completed binding at unit norm | 142–146 |

The last two are identical up to 64 and separate once reflection matters. For the per-particle rule the maximum load is $\beta/(2C)=2.0159$, below the first observed growth band. In the total-energy test, the loads at 192 and 208 are 359.709 and 388.180. Neither exhibits exponential growth above the numerical cutoff.

**Fragile light-count alignment.** The count-2 load 2.13474 is close to the first band's peak 2.13324. Count 4 reaches 5.35744, just above the second band's 5.35618 edge. The zinc calibration required to enter that band is 8.75394 MeV per nucleon. The AME2020 value for Zn-64, 8.73591, puts count 4 outside. Using $4C$ as anchor gives the same loss of the count-4 flag. Substituting evaluated binding directly gives loads 0.51216 for deuterium and 6.51450 for helium-4, both outside growth. The [paper's walk](SIERPINSKI_COUNTS.md) evaluated at small integer counts is not an isotope-specific light-nucleus measurement.

**Between counts.** A numerical search refines local minima of the three stability criteria on a 0.1 load grid with successive parabolic steps. Linear interpolation of the *total binding* between integer steps locates growth examples at 7.764, 19.300 and 20.366, among others. These are neither integer hits nor unique predictions. The JSON reports all detected minima above cutoff. Fine bands can be missed. A separate diagnostic feeding all 2,548 evaluated bindings into the same conversion flagged five entries, Li-5, Be-6, B-7, C-8 and Mg-33. The last falls in a higher interval near 57.882–58.065. This use of data as input is a sensitivity check, not a prediction.

## 3. A scale-independent restriction on the three original bands

The seven conventional shell counts $2,8,20,28,50,82,126$ apply to a single species. Paper XIII's bulk input is $A=Z+N$. To give the proposed bridge a separate test, substitute a species count $k$ in the walk, explicitly treating this as an extension. For $X(k)=B(k)$ or $\Sigma_k$, a load $sX(k)$ lands in one of the three original intervals $(l_j,h_j)$ only if

$$s\in\bigcup_j\left(\frac{l_j}{X(k)},\frac{h_j}{X(k)}\right).$$

Membership is constant between consecutive endpoints. Enumerating every such interval gives **at most two of the seven counts simultaneously** for either walk, even allowing $s$ to vary freely. For total binding the possible pairs are (8,20), (20,50), and (28,82). The raw walk also admits (50,126). This conditional limit applies to the three original bands and their reported endpoints. It does not exclude other bands at higher loads, a different loading law, or a different physical observable. At linear order, changing the gain parameter from 1 to a constant $\tau>0$ rescales the load by $(1+\tau)/(2\tau)$, already covered by this test.

## 4. What measured neutron gaps require

Using the two hash-verified [AME2020](https://doi.org/10.1088/1674-1137/abddaf) extracts, compute the even-even gap $D(Z,N)=2B(Z,N)-B(Z,N-2)-B(Z,N+2)$. There are 551 complete triplets. The mean absolute error of the reflected bulk walk's second difference is 1.4573 MeV. This evaluates the binding envelope itself. The stability calculation supplies no formula converting growth into MeV.

| Isobar pair | Evaluated gaps (MeV) | Within-pair difference (MeV) | Bulk gap for both (MeV) |
|---|---:|---:|---:|
| Sn-132, Te-132 | 6.527132, 0.489682 | 6.037450 | −0.032685 |
| Pb-208, Po-208 | 4.983103, 0.796686 | 4.186417 | 1.174334 |

As in [Proof 28](../../proofs/isobar-error-floor/) and the [walk comparison](SIERPINSKI_COUNTS.md), any deterministic response to mass alone ties both members of a same-mass pair. Among 146 pairs across 42 mass numbers with exactly one conventional neutron closure, the closure member has the larger gap in 137, with a median advantage of 3.471 MeV. For $65\le A\le208$ this holds in all 93 pairs across 22 masses. Pairs share nuclei. These are descriptive comparisons, not independent trials.

Even extending the total-energy rule to the neutron count alone gives identical growth flags for both members in all 146 comparisons. The raw sum distinguishes six pairs. A different observable could give a different result. A useful follow-up has to specify independent proton and neutron inputs and an energy response before checking the Sn–Te and Pb–Po differences. Adjusting a common energy scale cannot generate those differences from $A$ alone.

## Reproduction

Run `python verify_loading_scale.py --plot` in this directory using Python 3.10+, NumPy, SciPy and Matplotlib. The script reads the previously computed three intervals from [gate-pulses.json](gate-pulses.json) and re-integrates at the test loads. Data provenance is in [Proof 28](../../proofs/isobar-error-floor/data/SOURCES.md) and the [expanded sample note](ALPHA_ISOBARS.md). The script uses the paper's calibration for the primary test and keeps both alternative anchors separate.
