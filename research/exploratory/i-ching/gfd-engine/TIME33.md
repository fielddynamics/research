# Do TIME-face vortices generate gravitational time dilation?

*GFD Study 33 · Six coordinated experiments and an independent solver*

**We found intermittent phase winding in the experimental six-site core. We did not find a common clock rate or universal acceleration.** The strongest evidence comes from switching two parts of the model off separately. Removing nonlinear contacts preserves loops while eliminating the measured rate difference. Removing core hopping preserves the rate difference while eliminating the loops. In these runs winding is neither necessary nor sufficient for that rate difference.

Open **Experiments → TIME** inside the Field Lab or use **GFD-TIME-Lab.html** offline. Select **Strongest loop**, compare the two rates, then set **Contact → Off**. Select the **3+1 lift** with contacts on for the complementary test. The chart and download rerun the selected single-cell experiment. The five-cell table is a fixed benchmark. Time, amplitude, current and length use model units.

## Test design

Each chamber has 16 subchannels × 4 faces. The [Study 31](CORE31.md) variants use 128 surface amplitudes and six core sites. The lift embeds the original scalar and vector with no axial hopping. The plain octahedron adds twelve bonds. The corner variant also couples the two additional core modes to the surface. This last coupling is an experimental choice. The paired TIME faces communicate through the core. No edge joins them directly. Cuts remove both directions of selected links, leaving all surface connections intact.

The common reference starts with a **real A012 amplitude of 0.75** and all other amplitudes zero. It carries no current at release, though picking a tile breaks some symmetries. Contact strength is one unless changed. One-cell runs sample 400 times through t = 8. Spatial runs use an evolving central source surrounded by four or sixteen additional cells. The Hamiltonian includes no gravity term, imposed clock multiplier, prescribed circulation or π schedule.

The [I Ching and Chinese Pascal mapping](WALK32.md) is used to choose controls. Pairing corresponding bits of two trigrams gives a word (c,u,k) and face f = c XOR u XOR k. The four reflected parity tests select the same 24 addresses as multinomial weight 105. Wind → Fire gives 123, tile A012 with negative sign. Wind → Lake gives 132, A013 with positive sign. Earth → Wind gives 011, A001 outside this shell. The audit verifies all 64 mappings. These are mathematical encodings. The historical material does not supply a force law.

## Six findings

1. **Formation.** Three consistently directed currents on an octahedral triangle must also show phase winding of ±2π. A012 produced at least one such triangle in 356/400 samples with full corner coupling, 272/400 with only TIME inputs and 372/400 with TIME inputs removed. The plain octahedron with only TIME gave zero. For the full corner run, the longest same-face, same-sign sequence was 45 samples. A001 showed 221 loop frames even though the aggregate signed current vanished. [Formation](FORMATION33.md)
2. **Phase locking.** The overlap-weighted phase concentration of the two 16-component TIME faces was 0.2935 for A012 and 0.1332 for TIME-only inputs. Deliberately prepared equal and opposite faces each gave 1. Transfer and winding coexist with changing relative phase. [Phase](PHASE33.md)
3. **Registration.** Increasing A012 amplitude from 0.375 to 1.125 moves the first B power peak earlier, from 0.433996 to 0.423074. The first resolved positive pulse of core-to-B transfer ends later, from 1.724966 to 1.785671. Both shifts persist in the lift. The two events are operational timers. Neither establishes completion of all recursive records. [Registration](REGISTRATION33.md)
4. **Local rates.** At t = 1 the two normalized rates on the same TIME face are 1 and 0.869694. A pair of previously prepared stationary circulating fields also has different intercell rate gradients despite the same sign of current on the +X to +Y edge. Conjugating those states flips the current and preserves both rates. [Clocks](CLOCKS33.md)
5. **Spatial response.** In five cells the mean contact-sensitive inward log contrast between t = 1 and 2 was 0.124844. Seventeen cells gave 0.124904. The reference contrast is zero. A disconnected center still gives a contrast because it alone is occupied. The run does not determine an inverse-distance law. [Spatial study](SPATIAL33.md)
6. **Acceleration.** Two weak probes at the same neighbor show opposite changes of inward centroid acceleration relative to vacuum at t = 1. At t = 1.5 their signs exchange. The proposed log contrast remains positive. [Probe tests](ACCELERATION33.md)

## Why local phase rates split

A common lapse N would multiply the vacuum rates of ideal clocks equally. We implemented a narrower check of this hypothesis on two *instantaneous* relative phase responses. Both use an infinitesimal equal-phase perturbation on two TIME tiles with diagonal energies 3 and 1 and no direct hopping between them. The first pair avoids all nonlinear contacts. In the second, one site touches a loaded contact. Taking the perturbation perpendicular to that site's amplitude sets the first variation of the load to zero. The phase speed of that site still shifts by g r/(1−r). Consequently

    r² = (|A012|² + |A312|²) / 2
    N_reference = 1
    N_sensitive = 1 − g r / (2(1−r))

Numerically stepping perturbed copies agrees within 2.1 × 10⁻⁸ on the tested cases. A rate split is already present before any vortex appears. The formula measures a local interaction effect. It gives no justification for identifying either probe as proper time. It also shows why reading just one delayed process could suggest time dilation.

## Independent acceleration audit

For a static weak field, interpreting a positive N as a lapse would suggest **a ≈ −c²∇ ln N** for slow motion. The sign toward the center is then that of ln(N_neighbor/N_center). Here the source evolves, the probes spread and there is no calibrated speed scale. We test that sign as a candidate prediction. Gravity in general relativity also involves spatial geometry and, in rotating situations, additional metric components.

The first solver subtracts opposite perturbations in the nonlinear engine. The second uses the engine's sparse operator and contact list but independently integrates the source and linearized probe equations with SciPy DOP853. Each real-linear variation ξ on a contact pair obeys

    i ξ̇ = H ξ + g [r ξ/(1−r) + z δr/(1−r)²]
    δr = Re(z†ξ)/(2r).

At zero pair load the entire nonlinear variation is zero. Both methods average two orthogonal initial probe phases in power, normalize the centroid and subtract vacuum propagation. The independent solver uses a five-point second derivative at spacing 0.002. It agrees with the original five-cell acceleration measurements to within 1.6 × 10⁻⁷ over twelve values. These share a geometry and differ in computation. This is an internal consistency test.

**Change in inward centroid acceleration at t = 1**, in bond lengths per model time squared. Negative means less inward curvature than the same probe in vacuum. It does not by itself imply outward travel.

| Solver geometry and core inputs | A001 | A012 | A013 |
|---|---:|---:|---:|
| Five cells, full corner | +0.00047627 | −0.00037417 | −0.00017790 |
| Seventeen cells, full corner | +0.00045141 | −0.00035062 | −0.00016483 |
| Five cells, original 3+1 lifted | +0.00045953 | −0.00037115 | −0.00018323 |
| Five cells, TIME only | +0.00009417 | −0.00030356 | +0.00006072 |
| Five cells, except TIME | +0.00039569 | −0.00037304 | −0.00015909 |

**The matched Pascal pair is particularly informative.** A012 and A013 have indistinguishable vacuum centroids at the tested times within 10⁻¹¹. With only TIME faces connected to the core, the fixed A012 source gives their excess responses opposite signs at t = 1. This is evidence for sensitivity to which channel is excited. The source chooses an address, so the difference cannot be assigned to permutation sign alone.

## Scope and next discriminating test

A directed phase loop on a graph is more specific than total bond activity. It does not establish a continuous hourglass vortex in space. A common scalar change of time fails for these local probes, and this log gradient fails as a universal sign rule for the measured wave response. A distinct collective description at long wavelengths is still open. The next test would use a localized stationary source, match the vacuum dispersion of extended packets, and ask whether a single independently measured redshift predicts their relative motion as wavelength and domain size increase.

## Reproduction

Run in the extracted engine folder with Node.js, Python, NumPy and SciPy. Browser tests also use Playwright and Chromium. Use the CHROMIUM environment variable for a nonstandard executable path.

    python -B bundle.py
    node audit33.js
    OPENBLAS_NUM_THREADS=1 python -B tangent33.py
    python -B time33_browser_test.py
    python -B axial31_browser_test.py

The six track reports give their individual commands. The data33 directory includes six JSON reports, three single-cell A012 CSV traces and independent tangent results. Mask 15 keeps all inputs, 1 keeps TIME alone and 14 removes TIME. CSV columns j0 through j11 use the bond order exported from observe31.js. The replay checks include exact output comparisons on the release platform. For another numerical runtime use the individual assertions and compare with tolerances. The --write option regenerates the Node and Python outputs respectively. Rebuild the bundle after regeneration.
