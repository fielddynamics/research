# Do the three register sectors generate gravity?

*GFD Field Lab · Study 34 · Six coordinated experiments*

**The engine generates local directed loops even from an equal-phase launch in a symmetric cluster. It does not give all clocks a shared slowdown or all probes a common acceleration in these experiments.** The full 22 + 21 + 21 decomposition identifies where rotation resides, how the nonlinear term can populate a missing sector and how global symmetry can coexist with local circulation.

## Try it in the engine

Open **Experiments → Sectors** in the Field Lab or open **GFD-Sectors.html** directly. Use the default TIME orbit A012 → A031 → A023 and keep nonlinear contacts on.

1. Compare +120°, −120° and equal phase. The first two preparations have opposite directed core loops in all 400 samples. The third has zero. Their initial power, tile occupations and energy agree.
2. Keep equal phase and switch to five cells. The cluster remains invariant, while the three off-axis neighbors develop loops. The display counts local winding separately from total sector power.
3. Return to one cell, select the equal mixture of 0 and +, and move to t = 8. The initially absent negative sector now has 1.053% of the power. Turning contact off keeps it empty.
4. Below the replay, switch the separate acceleration table between five and seventeen cells. At t = 2 compare the two signed Pascal probes in the final column.

No force, prescribed temporal rescaling, gate rotation or digit sequence is applied inside the evolution. The replay uses the existing Engine.step dynamics. The table uses archived integrations with weak probes.

## What changed in the simulation

The earlier simulator already advanced every address. This study adds preparation, projection and observation of all three sectors. Each 64-component chamber has one fixed tile and 21 three-address orbits. On each orbit, use the three-point Fourier transform with ζ = exp(2πi/3). Our convention is z(Ri) = ζᵐ z(i), m = 0,+1,−1. Hence

    64 = (1 + 21) + 21 + 21.

The six axial sites add two triples. A complete isolated corner cell has sector dimensions **46, 44, 44** across two chambers and the core, totaling 134. In a cluster R also permutes cells. The audit verifies every sparse matrix entry and contact pair under that simultaneous rotation in the one-, five- and seventeen-cell geometries. Within each chamber, one I Ching address is an ordered pair of trigrams, and R(a,b) = (b,a XOR b). The 64-address check reproduces every Chinese Pascal orientation and identifies the 24 maximum-weight records. The [gate calculation](GATES34.md) distinguishes the four Fano triangles, the signed shell and the rotating sectors.

The TIME orbit is Wind → Fire → Lake → Wind. It is the final unseen triangle broken by the step 41 observation in the earlier octal π walk. That fact concerns sampling. It supplies no intrinsic clock for this experiment.

## Findings across the six tests

| Question | Result |
|---|---|
| [Can a missing sector emerge?](POPULATION34.md) | A pure sector stays pure under the symmetric equations. Combining invariant and positive components generates negative power with leading fraction 0.0527851 t². A single tile already contains all three sectors. |
| [Do the TIME faces counter-rotate?](THROAT34.md) | They retain the same global character. Outward winding classes reverse modulo three. Both actual 12-edge rims were fully directed with opposite signs in 2/400 positive and 0/400 negative samples. |
| [Does winding supply a shared clock?](CLOCK34.md) | First B peaks occur at about 0.460, 0.423 and 0.423 for 0,+,−. Core pulse endpoints occur at 0.868, 2.457 and 1.247. The two local rate probes disagree. No full return is detected from 0.5 to 24. |
| [Does the signed order-six map become a time step?](CYCLE34.md) | Its algebraic order is six. A required 110 → 101 transition would increase conserved energy by 4 times launch power. That excludes a universal lossless step in this model. |
| [Does transmission choose the Paper 07 ratio?](WEIGHTS34.md) | Equal mixing of the three contrast sectors gives 233/137 at short times. The corner model's long-time ratio of mean powers is 1.296180, compared with 17/13 ≈ 1.307692. The test does not derive the determinant or α²¹. |
| [Does the spatial response become universal?](FORCE34.md) | Even after averaging the two handed preparations, the rotation-dependent change of acceleration has opposite signs for two probes with matching vacuum centroids. |

## Local circulation in a globally invariant field

The survey ran all 21 nonzero position orbits with three pure preparations per orbit. In isolation every equal-phase launch gave zero core winding. Every rotating launch produced winding in 391 to 400 of the 400 samples. The eight signed Pascal orbits all reached 400 for both rotations. Some unsigned orbits did too. A directed loop requires three same-direction bond currents above 10⁻⁸ and the corresponding principal phase winding of ±2π. This is a graph measurement, without a continuous fluid interpretation.

A single resolved interface at port 0 preserves R. A single link at port 1, 2 or 3 breaks it. For the same equal-phase TIME launch the latter three choices each gave peak rotating power in the source of 11.08% of total power and 221 loop frames in the receiver. Selecting one off-axis port explicitly breaks the symmetry.

With all four links present, the complete cluster recovers the symmetry. The center and port 0 neighbor lie on its fixed axis. The other three neighbors rotate into one another. Symmetry relates their fields without requiring each of them separately to be invariant.

| Geometry | Center | Port 0 | Each of ports 1, 2, 3 |
|---|---:|---:|---:|
| Five cells | 0 | 0 | 229/400 |
| Five cells, contact off | 0 | 0 | 222/400 |
| Seventeen cells | 0 | 0 | 263/400 |
| Seventeen cells, contact off | 0 | 0 | 246/400 |

The five-cell count becomes 225/400 with a 100× higher current threshold and 456/800 at twice the sampling frequency. Global rotating power stayed below 10⁻²² of total. Local winding here needs no prepared handedness. The geometry and the launched TIME orbit still single out an axis. This result does not establish an autonomous choice of one global handedness.

## The controlled gravity comparison

The default orbit uses amplitude 0.75/√3 on three tiles with equal, increasing or decreasing phases. The occupied tiles have no mutual hopping, so all three start at power 0.5625 and energy 0.712385545. Only phases change. The extra six-site corner law is a proposed extension of the original four-coordinate Origin. It keeps both chambers and their resolved interfaces.

For each preparation, a neighboring probe's power centroid is measured along the inward axis relative to its propagation in vacuum. Let aₘ denote the second derivative of this difference. To remove the part changing sign with the preparation, we measure

    Δa = (a₊ + a₋)/2 − a₀.

This comparison includes every response to changing the phase configuration. It cannot isolate a unique force due to the vortex. A positive value means greater inward curvature than in the equal-phase comparison. A negative value alone does not mean outward motion.

**Independent tangent solver at t = 2**, in bond lengths per model time squared.

| Neighbor probe | Five cells Δa | Seventeen cells Δa |
|---|---:|---:|
| A001 | +0.00012726 | +0.00019621 |
| A012 | +0.00003000 | +0.00010426 |
| A013 | −0.00012496 | −0.00016634 |
| Equal-phase triple | +0.00054826 | +0.00060522 |
| Positive triple | +0.00003241 | +0.00009879 |
| Negative triple | −0.00048993 | −0.00039051 |

The A012 and A013 vacuum centroids agree within 10⁻¹² on the sampled stencil. Each triple probe has its own vacuum subtraction. The contact probe's five-cell inward log-rate contrast increases by +0.028286 under the same even comparison at t = 2. The reference gives zero. No positive common scale times that one measured contrast predicts these opposite changes. For the oscillating source the log-gradient rule is a proposed diagnostic, motivated by static weak-field gravity. The simulations infer no spacetime metric or SI gravitational constant.

The independent Python run integrates the exact real-linear tangent equation with DOP853, using the same sparse spatial operator as the JavaScript solver. It compares 36 five-cell tile readings against centered ± perturbations with two quadratures. The maximum absolute difference is below 1.8 × 10⁻⁷. Halving the tangent stencil from 0.002 to 0.001 changes the five-cell readings by less than 6 × 10⁻¹⁰. The seventeen-cell check tests boundary sensitivity. It is too small to infer a radial law or continuum limit.

A useful next discriminator is a stationary localized source and several long-wavelength probes with matched vacuum dispersion. Predict their motion from independently measured redshifts, and test how the residual differences scale with wavelength and box size. A smaller common term could coexist with the channel-dependent effects here.

## Reproduction

Run inside the engine directory with Node.js, NumPy and SciPy. Browser checks use Playwright and Chromium.

    export OPENBLAS_NUM_THREADS=1
    node audit34.js --tracks
    python -B gate34.py
    python -B cycle34.py
    python -B weights34.py
    python -B gravity34.py
    python -B bundle.py
    python -B sectors34_browser_test.py

The data34 folder contains the six investigations, algebra checks, survey, tangent results and five replay CSV files. CSV power fractions fixed, plus and minus refer to the whole system. a0, ap, am and their b and o counterparts record the central chambers and core. j0 through j11 follow observe31.js. Column J is the +X to +Y current. Columns loops0, loops1 and so on count wound faces per cell. Exact replay comparisons use the release runtime. To regenerate data use the individual Python scripts, then node audit34.js --tracks --write and rebuild. The full previous-study regression suite remains available via verify.py.
