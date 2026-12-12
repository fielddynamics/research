# Field closure from the oxygen threshold to the BBP core

[Lab index](README.md) · [Octahedral derivation](test-54-bbp-core/README.md) · [Illustrated PDF](test-54-bbp-core/bbp-core.pdf) · [100,000-period ledger](test-53-pi-100k/pi-periods.csv)

The near poles of the Bailey–Borwein–Plouffe (BBP) formula yield exactly the two complex coefficients of the 50/50 register read. A circulating state on the octahedral graph also needs a phase relation across the three axes. The calculations below separate that choice from the measured nuclear energies.

![BBP mirror plane and the core viewed along the body diagonal](test-54-bbp-core/bbp-core.png)

## What survives in the nonlinear model

[Tests 55–58 in one figure](test-57-face-intensity/settlement.pdf)

Three different statements involve equal shares. The BBP coefficients have equal squared magnitudes. An equal-amplitude pair of chambers also has equal chamber power at any relative phase. Equal **exchange-parity** weights arise for matched profiles at quadrature. Only this last split determines a conserved symmetry constraint in the chamber comparison.

[The operator calculation](test-55-native-settlement/) shows that circulating the axes at fixed profile costs exactly zero native energy. [Counting the entire face](test-57-face-intensity/) reverses the centre contrast and limits a separate collective cost to 97.865 keV under the stated unit-drive convention. [A different stationary profile](test-56-chamber-phase/) gives 104.235 keV at the default parameter and assumed conversion, compared with the known 112.829570 keV residual. The [stability calculation](test-58-quadrature-stability/) finds a growing perturbation even at fixed symmetry weights. Neither mechanism derives a nuclear mass correction.

## What a chamber boundary can change

The [existing filtered receiver](test-59-boundary-ports/) couples to the transverse disturbance while remaining silent on both reference states. In a model that feeds the difference between registered faces back into the cell, [a finite interval](test-60-return-window/) suppresses exponential growth. Even then a tiny change in exchange weights permits [large nonlinear beats](test-61-phase-drift/). The strength of this return is an added parameter.

[Comparing the local intensities](test-62-intensity-lock/) removes the zero-frequency linear drift of total chamber share at the tested strength 21 and native axis orientation. Two remaining disturbances are visible in the original tile intensities and in the squared difference of coherent amplitudes. They are invisible in the separate two-contrast intensities at first order. This distinction gives a direct test of what a boundary measurement can detect. Both added terms vanish at the reference states, so the 8.595 keV discrepancy remains.

## Where to start

| Question | Experiments | Report |
|---|---|---|
| How does packing change the binding comparison? | [Original plan for 21–25](reports/original-plan-21-25.md) · [Completed plan](TETB_PLAN.md) · [Quartet curvature](test-27-quartet-curvature/) | [Tests 26–28](shell-lab-26-28.pdf) |
| How do neighbouring nuclei and a body diagonal enter the calculation? | [Oxygen and zinc](test-29-recursive-packing/) · [Neighbour comparisons](reports/neighbors-30-32.pdf) · [Four gains](test-34-four-gains/) | [Tests 30–33](reports/axis-and-mev-30-33.pdf) |
| Can the model sustain a sharp step in binding? | [Midpoint bound](test-35-native-midpoint/) · [Resonance](test-40-resonant-step/) · [Polarization](test-43-polarization/) | [Four neighbours](test-43-polarization/four-neighbors.pdf) |
| Does a return of 1/64 explain oxygen? | [Screening](test-44-oxygen-screening/) · [Exact return](test-45-hexagram-return/) · [Mode weights](test-46-quartet-modes/) | [Oxygen gap](test-46-quartet-modes/oxygen-modes.pdf) |
| What happens at the midpoint and reset? | [Three curves](test-47-closure-curves/) · [Energy routing](test-48-mode-routing/) · [Symmetry](test-49-reset-symmetry/) · [Rotation](test-50-orientation-cycle/) · [Address memory](test-51-address-memory/) | [Reset comparison](test-51-address-memory/resets.pdf) |
| Does the first 3, 4, 5 pattern recur? | [93 periods](test-52-midpoint-controls/) · [100,000 π periods and matched control](test-53-pi-100k/) | [Walk comparison](test-53-pi-100k/pi-100k.pdf) |
| Which states carry a current? | [BBP and the core](test-54-bbp-core/) · [Signed currents](test-54-bbp-core/current.csv) | [Octahedral core](test-54-bbp-core/bbp-core.pdf) |

## Three meanings of half

1. **Mode composition.** In [Test 48](test-48-mode-routing/), the responsive line has half its squared norm in channel detail and half in subchannel detail. This follows from the two projectors.
2. **Phase read.** At 32 distinct pairs out of 64 the proposed clock gives $f=17$. For a pure responsive input and the phase-preserving gate, the two output coefficients are $(1+i)/2$ and $(1-i)/2$. Each has squared magnitude $1/2$. The signed real read gives different powers.
3. **Sampled coverage.** In the [π ledger](test-53-pi-100k/distribution.csv), exactly 22,152 of 100,000 periods had six of the twelve responsive addresses at the midpoint. Across all periods the average was 6.06136, compared with 6.06069 in the control. Repeated visits also separate the discovery midpoint from the time midpoint. The first period reached 32 discoveries at step 54 of 332.

## From poles to circulation

The [BBP ladder proof](https://github.com/fielddynamics/research/tree/main/proofs/bbp-coupling-polynomial-ladder) places the near neighbours at $p_\pm=1\pm i$. At the endpoint of the half-axis integral the logarithm arguments are

$$1-\frac1{p_\pm}=\frac{1\pm i}{2}.$$

The ratio is $i$. The equality connects two coefficients at particular values of their respective variables. It supplies no law identifying integration distance with time or address count.

The six [register groups](test-54-bbp-core/groups.csv) each hold $1/6$ of the midpoint signal power. Their centres lie at two depths on three rays. On the separate [15-site graph](https://github.com/fielddynamics/research/tree/main/proofs/vortices-of-the-stellated-octahedron), the chosen phase relation across axes determines whether six equal vertex powers accompany a standing state or a winding state. Conjugation reverses the winding current. A mechanism selecting that phase and a physical energy scale remains open.

## Nuclear comparison

Using the lab's AME2020 atomic convention, oxygen-16 gains 14.43666565 MeV over four helium-4 atoms. Twice the carbon-12 gain exceeds that oxygen gain by 112.82957 keV. The exploratory rule using one sixty-fourth of the measured carbon gain gives 113.66793 keV. Its 838 eV discrepancy exceeds the mass uncertainty. [Test 51](test-51-address-memory/) bounds the contribution from individually adjustable cell phases at 58.794 keV for its single-parent load and fixed denominator. Neither the π statistics nor the BBP coefficient identity establishes a nuclear impedance.

## Reproduce the checks

From the repository root, run the commands below. The individual scripts write their outputs beside the scripts. The full [lab runner](run_lab.py) regenerates the results in a temporary directory.

~~~sh
python proofs/bbp-coupling-polynomial-ladder/verify_bbp_coupling_polynomial_ladder.py
python proofs/vortices-of-the-stellated-octahedron/verify_vortices_stellated_octahedron.py
python research/nuclear/shell-closure-lab/test-54-bbp-core/verify_core.py --plot
python research/nuclear/shell-closure-lab/run_lab.py --plot
~~~

The two inherited verification logs record [61 BBP checks](test-54-bbp-core/verification/bbp-ladder.txt) and [81 vortex checks](test-54-bbp-core/verification/vortices.txt). Test 54 checks the new calculation separately. For the 31-million-digit check, see the [MPFR and integer verification instructions](test-53-pi-100k/README.md). The verifier can regenerate the prefix without a downloaded digit file.
