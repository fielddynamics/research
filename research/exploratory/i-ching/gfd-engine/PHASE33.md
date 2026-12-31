# Study 33 · Do the two TIME faces lock?

**A one-sided impulse excites circulation and transfer, yet the two TIME faces do not settle to a shared fixed phase in this window.** At the same power, deliberately prepared inversion-even and inversion-odd impulses maintain exact phase relations of 0 and π respectively. The model permits both signs.

## Measurement

Use the two 16-vectors of complex TIME amplitudes A and B on face zero. Pair identical tile addresses under spatial inversion. As in [Study 30](THROAT30.md), no hopping bond directly connects these faces. Measure the complex overlap Z = A†B. The phase of Z is unchanged by an overall phase turn of the cell.

Over an observation window compute

    lock      = |Σ Z| / Σ |Z|
    alignment = Σ |Z| / Σ (‖A‖ ‖B‖)

Lock is the concentration of relative phase, weighted by overlap. Unity requires constant relative phase wherever Z is nonzero. A zero overlap contributes zero weight. Alignment tests whether the two face patterns are proportional, allowing a different complex scalar each sample. Individual channels can behave differently. These observables do not count phase winding around a spatial loop.

Measure transfer separately by summing the signed currents from all six core sites into all sixteen B TIME tiles at each sample and taking the RMS of that sum. Other paths also feed B. This quantity measures exchange across a boundary and cannot uniquely identify power that originated at A TIME. Cycle RMS uses the divergence-free projection on all twelve core bonds.

## Results

One cell, empty core, g = 1, 400 post-launch samples from 0.02 to 8 in model units. Late lock samples (4,8]. Single real tile amplitude 0.75. [Study 32](WALK32.md) assigns A012 to Wind → Fire, a Chinese Pascal shell address with negative sign. A001 is an unsigned comparison. Both are on face zero. All surface bonds stay active. Masks 15, 1 and 14 preserve all, only TIME or all except TIME face links to the core.

| Input | Core | Mask | Lock | Late lock | Alignment | Core → B TIME RMS | Cycle RMS |
|---|---|---:|---:|---:|---:|---:|---:|
| A012 | corner | 15 | .2935 | .5308 | .1957 | .005644 | .004637 |
| A012 | corner | 1 | .1332 | .3413 | .1260 | .002362 | .001308 |
| A012 | corner | 14 | .2153 | .1301 | .1854 | 0 | .005366 |
| A012 | oct | 15 | .3372 | .5168 | .1619 | .004190 | .002599 |
| A001 | corner | 15 | .2868 | .4734 | .2489 | .018182 | .003756 |
| A001 | corner | 1 | .2174 | .2793 | .3399 | .017329 | .004666 |
| A001 | corner | 14 | .5607 | .4104 | .2930 | 0 | .002068 |
| A001 | oct | 15 | .2838 | .3992 | .2298 | .018213 | .001742 |
| (A012 + B012)/√2 | corner | 15 | 1 | 1 | 1 | .011942 | .002520 |
| (A012 − B012)/√2 | corner | 15 | 1 | 1 | 1 | .008182 | .005288 |

Simultaneous chamber exchange and inversion of the core axes preserves the isolated equations. The last two preparations start in symmetry sectors, so uniqueness and overall sign covariance keep B = ±A. Their high lock is a control for the read. The differing cycle magnitudes show why a phase concentration alone cannot determine the vortex strength. With TIME links cut, mean B TIME power remains .04319 for A012 and .03766 for A001 despite exactly zero core flux into that face.

These measurements constrain a particular phase relation in finite time. They cannot rule out later locking, a phase relation in a subset of subchannels, or a different stationary field. A fixed overlap phase would still require independent clock and force tests to establish a gravitational effect.

## Audit

Run `node phase33.js` for ten JSON records. The test checks the absence of direct TIME bonds, reciprocal cuts, norm and energy conservation, prepared phase signs and control outcomes. Resampling both full corner impulses at 0.01 changes the reported concentrations and alignment by less than .002 and the two RMS measures and mean B TIME power by less than .00006. The six corner cycle RMS values from one-sided launches also agree with the independent formation track to six decimal places.
