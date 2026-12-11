# Frequency matching through the registered Field Origin

The Sierpiński antenna reading suggests coupling matched spectral responses at the two time faces. This calculation tests that idea on the repository's existing nonspatial registered-overlap model. The vertex reads amplitudes in the two chambers and applies a signed response to their overlap. The calculations do not identify the dimensionless carrier spectrum with measured electromagnetic resonant frequencies.

## What one frequency match selects

In the dark-centre collective sector, the identical chamber generators have three unperturbed carrier eigenvalues

\[
-\frac{119+\sqrt{11041}}{20},\qquad
-\frac{119-\sqrt{11041}}{20},\qquad 1.
\]

They are approximately \(-11.203808\), \(-0.696192\) and \(1\) in the chosen Hamiltonian frame. An additive frequency shift changes the common phase. The gaps are the quantities entering resonance. The row-closed, empty-core winding preparation lies exactly in the third band. Each of the three bands is triply degenerate in spatial orientation. The two chambers are frequency matched because they have the same local generator under the registered time-face comparison. This equality does not fix a direction inside the spatial triplet.

The same-frequency projection of the cross kernel is \(C_{\rm res}=\sum_r P_r C P_r\). Exact spectral projectors give its three coefficients in the normalized chamber metric as

\[
\frac7{12}+\frac{875\sqrt{11041}}{132492},\qquad
\frac7{12}-\frac{875\sqrt{11041}}{132492},\qquad -\frac16.
\]

In that metric, the fraction of the squared Frobenius norm outside the same-frequency blocks is \(1158356/1490535\), about 77.7%. This measures cross-frequency matrix elements in the inherited kernel. It is not the fraction of physical exchange carried by them. A single narrow resonance can read the winding band, while the full vertex includes substantial cross-band response. The Sierpiński refinement motivates a hierarchy of modes. Its scale ratios alone provide neither these eigenvalues nor a physical time calibration.

[Antenna and spectral read](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/vertex-research/ANTENNA_AND_SPECTRAL_READ.md) · [Registered kernel](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/vertex-research/REGISTERED_SPECTRAL_VERTEX.md)

## Nonlinear matching of frequency sums

Write the interaction-picture overlap as \(\chi(s)=\sum_\delta\chi_\delta e^{i\delta s}\), where \(\delta=\omega_r-\omega_l\) and \(\chi_\delta\) includes the registered kernel matrix element and the carrier amplitudes. The existing finite-capacity vertex has \(g(u)=\alpha u+O(u|u|)\) near zero, with \(u=\operatorname{Re}\chi\) and \(\alpha=(1+t)/u_0\). The occupation equation is \(\dot N_A=2g(u)\operatorname{Im}\chi\), so to leading order the phase-averaged flux is

\[
\overline{\dot N_A}=\alpha\operatorname{Im}\sum_\delta\chi_\delta\chi_{-\delta}.
\]

A single detuned overlap contributes zero at this order. Two terms with opposite detuning survive as a product. In mode labels the condition is \(\omega_{A,r}+\omega_{A,s}=\omega_{B,l}+\omega_{B,m}\). Phase still matters: a real product gives zero signed transfer. This is pair exchange through the common vertex, without any spatial propagation term. Equivalently, for \(\alpha\) fixed, the quadratic overlap responds to summed frequencies as well as to directly matched carriers.

I used the inherited registered kernel, prepared the winding and lowest carrier channels, and ran the full 33-amplitude nonlinear equation over a beat period in the small-amplitude limit. The detuned case uses a single mismatched pair. In the swapped-pair case the two-frequency mixtures are chosen so that the net diagonal overlap is zero. The predicted and measured occupation exchanges are shown in the same scaled, dimensionless units.

| Initial spectrum | Leading mean flux | Full model at amplitude scale 0.005 |
|---|---:|---:|
| Same winding frequency in both chambers | 0.072505 | 0.072509 |
| One detuned carrier pair | 0 | 0.00000115 |
| Two swapped frequencies with opposite detunings | 0.961441 | 0.961206 |

These are short-time conservative exchanges. A permanent mean drainage would require a supply or return condition beyond the bounded cell.

[Finite-capacity vertex and exact flux](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/vertex-research/CONSTITUTIVE_VERTEX.md)

## Phase locking and orientation

In the one-carrier projection let \(c\) be the same-frequency matrix element, \(N\) the total occupation, \(z=(N_A-N_B)/N\), and \(\delta\) the relative phase. The energy is \(N\Delta\omega z/2+F_t((cN/2)\sqrt{1-z^2}\cos\delta)\). At a nonempty phase-locked state with \(\delta=0\) or \(\pi\), stationarity gives

\[
\Delta\omega=\frac{(1+t)c^2Nz}{u_0+|c|N\sqrt{1-z^2}/2}.
\]

The right side is monotone in \(z\). Thus this branch can maintain a fixed relative phase with nonzero bare detuning provided \(|\Delta\omega|<(1+t)c^2N/u_0\). In the one-winding-mode approximation with the repository's example \(t=1\) and unit occupation, the bound is about 0.2900 in model units. This is a projected frequency-pulling calculation. Cross-band terms matter for applying that particular number at finite occupation in the full model. The conservative fixed point supplies bounded phase oscillations locally, with no implicit damping or attractor.

Frequency matching is therefore the first filter. The degenerate triplet still carries the relative polarization. A common shift of time-face frequencies or an orientation-independent gain preserves the spatial Gram in the previous calculation. To resolve misaligned circulation, the time-face resonance must compare directional records or split the triplet into distinguishable channels through an interaction that acts on spatial orientation. This is the exact point at which the Sierpiński geometry could matter beyond a list of matched frequencies.

[Relative-orientation conservation](../flywheel-frame/REPORT.md)

## Reproduce

Run `python check_resonance.py` with NumPy, SciPy and SymPy. The source bundle includes the same Stage VII model as the preceding flywheel calculation. The script checks exact carrier and kernel projections and integrates the full vertex response with three preparations at four amplitudes.
