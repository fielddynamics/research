# Lattice 08 · Walsh duality and gauge-driven cavity transfer

**Conditional finite-graph theorems and numerical experiments** · 13 December 2026

[Eight-page paper](walsh_gauge.pdf) · [LaTeX](walsh_gauge.tex) · [47 symbolic checks](exact.txt) · [Transfer experiment](numerical.txt) · [Instability experiment](stability.txt)

**Can the four corners see a trapped midpoint state?** A static link pattern obtained from the Walsh partner of the central flywheel current can transfer up to 75% of the trapped population into the visible sector. A moving field can transfer nearly all of it. When the trapped doublet is equally populated, the coupled equations also give an exact instability criterion. This last result needs only a small initial perturbation, with no externally sustained drive.

![Visible occupation for three starting phases and the exact linear growth rate](instability.png)

## What the geometry establishes

1. The symplectic Walsh read on the 64 addresses acts by $-H_4$ on the four signed, singly covered gasket masks. The determinant $K$ and its Walsh image $\mathcal WK$ span the two common-excluded dimensions on the 21-dimensional register. Their Gram matrix has diagonal 6 and off-diagonal $-3$.
2. The exchange $\mathcal W T_1=-T_2$ maps a level-preserving current pattern to a level-changing pattern. This is a transformation of tables of coefficients. A Hamiltonian implementing that transformation has yet to be derived.
3. On the octahedron, 12 edge phases minus five independent vertex phase choices leave seven small transverse variations. The seven oriented face fluxes have Walsh multiplicities $3+3+1$. Only grade two transfers a trapped site amplitude to level six at first order in the divergence-free gauge.
4. With $N=[(1,1,1)]_\times$ and grade-two face coefficients $p$, the skew transfer block is $\operatorname{diag}(p)N$. This is the negative of the extra midpoint block from [Lattice 07](../07-hodge-chirality/README.md) when the coordinates are identified algebraically. Equal $p_i$ select the Walsh partner and suppress axial output for every trapped input. The geometric comparison alone does not establish a physical identification of flux with gravity.

## What changes when the field moves

![Single-probe transfer and frequency scan](resonance.png)

The link Hamiltonian uses a compact Maxwell energy with unit electric coefficient, magnetic coefficient $v^2$ and site hopping one. The free link frequencies are $v\sqrt2,2v,v\sqrt6$. The middle frequency matches the site phase gap $8-6=2$ at $v=1$. This choice is a test of resonance. The repository has no microscopic determination here of the two clocks.

| Experiment | Peak visible population | Observation |
|---|---:|---|
| Central pattern, free field | Below numerical resolution | Inversion symmetry blocks conversion |
| Static Walsh partner | 75% maximum | Exact ceiling on this one-parameter family |
| Free Walsh partner, 0.10 rad, matched | 99.78% | Probe limit over one predicted exchange period |
| Same probe, frequency ratio 0.85 or 1.15 | 27.52% or 26.72% | Sensitivity to the field clock |
| Equal populations, unit load, $10^{-5}$ rad seed | 96.11% | Peak by time 45 |
| Equal populations, unit load, no seed | Zero analytically | Equilibrium remains an exact solution |

The last two rows use an incoherent mixture of opposite circular states with density $P_8/2$. The linearized amplitude exponent $s$ obeys

$$
(s^2+4)(s^2+4v^2-\gamma/6)+2\gamma=0 .
$$

For unit load $\gamma=1$, the discriminant is negative for $0.57841\ldots<v<1.32241\ldots$. Inside this interval an arbitrarily small perturbation with a growing component is amplified. All three grade-two directions have the same rate. The growth does not choose a body diagonal. At $v=1$ the real growth exponent is 0.3511875 in inverse hopping time. Decreasing the seed tenfold should delay the onset by approximately 6.56 time units. The two measured delays to 10% occupation were 6.44 and 7.00.

**Physical scope.** The initial ensemble occupies the top of the finite site spectrum. It supplies energy for reversible conversion. The visible population is a projection of the site wave, measured with a phase reference. The Maxwell degrees of freedom reside on the links. This calculation establishes neither photon emission nor the macroscopic Maxwell, GR or AQUAL equations. The link variables, common charge, neutralizing background and field energy are explicit modeling choices. It remains to derive the preparation, coupling and relative clocks from the original flywheel.

## Reproduction

Run from this folder with Python 3, SymPy, NumPy, SciPy and Matplotlib. The scripts need no network, external inputs or files from adjacent studies. PDF compilation additionally needs pdfLaTeX with Latin Modern, geometry, fancyhdr, booktabs and microtype.

```sh
python verify_gauge.py > exact.txt
python dynamics.py > numerical.txt
python stability.py > stability.txt
python resonance.py
pdflatex -halt-on-error walsh_gauge.tex
pdflatex -halt-on-error walsh_gauge.tex
```

- [verify_gauge.py](verify_gauge.py) builds the 64-point transform and all incidences, verifies the register ranks, classifies every transverse linear perturbation and proves the static transfer identities.
- [dynamics.py](dynamics.py) checks gauge covariance and pure phases with 128 random trials. It integrates the site and link equations and records [peak measurements](transfer.csv) and [time traces](traces.csv). The output includes temporal and unwrapped Coulomb reference measurements.
- [stability.py](stability.py) independently checks the full linearized density equations, all twelve currents and the invariant pair of circular states. It integrates the two site waves without imposing the reduced equations. See [seed results](stability.csv) and [time traces](stability_traces.csv).
- [resonance.py](resonance.py) scans [121 clock ratios for two amplitudes](scan.csv), checks four overlapping cases against the full integrator and makes both figures. CSV time traces are subsampled. Peaks use the complete sample grid.

## Repository sources

- [Common mode and shared zone, §§1–4](../../exploratory/i-ching/COMMON_MODE_AND_SHARED_ZONE_PROOF.md) supplies the 21-dimensional space and the rank-17 projection.
- [Flywheel preprint and Supplement A](../../../proofs/flywheel-aqual/README.md) supply the signed masks, midpoint ordering and normalized corner map.
- [Stage IV Hodge construction](../../hadamard-null-cone-vortex-flywheel/archive/stages-I-VI/CORE_HARDENING.md) supplies the unweighted incidence spectrum.
- [Gauss source and electric normalization](../../electron-configurations/resonant-face-pairs/GAUGE_GAUSS_MATCHING.md) gives the previous gauge completion on a different graph and the independent electromagnetic normalization problem.
- [Spectral gravity read](../../hadamard-null-cone-vortex-flywheel/SPECTRAL_GRAVITY_READ.md) uses a two-cell, 72-coordinate Bloch model. Its microscopic susceptibility is outside this six-site test.
