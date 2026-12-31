# How far does the change in TIME-face rate extend?

**A contact-sensitive probe slows in neighboring cells. A second probe on the same face stays at its original rate.** A spatial contrast in the sensitive rate is already present at launch, when all six core amplitudes are zero. Turning off intercell hopping leaves a contrast even though every neighboring cell remains empty.

## Measurements

Launch real A012 with amplitude 0.75 on the center cell in the resolved [six-axis model](CORE31.md). The four neighboring cells attach through the four different ports. In the larger cluster each of the four has three additional neighbors. All 134 complex amplitudes of every cell evolve with no imposed time field. The [signed Pascal addresses](WALK32.md) A012 and A013 have words 123 and 132 with opposite signs. Keep the readout fixed when changing the launch.

Use the two instantaneous relative phase rates in [lapse33.js](lapse33.js), normalized to their zero-load rates. On each TIME face A the reference is 1. The sensitive rate is

    N = 1 − g r / [2(1 − r)],    r² = (|A012|² + |A312|²) / 2.

Here A312 means face 3, subchannel (1,2) in chamber A. The probe reads a contact that connects two faces. See [clocks33.js](clocks33.js) for checks by finite perturbation. Only positive rates are used. For the edge to neighbor j, define the inward log contrast as ln(Nⱼ / N₀). This is the sign expected for inward acceleration under a static lapse interpretation, with unit link length and propagation speed set to one. The freely evolving fields here are time dependent. Neither a physical unit conversion nor a static metric is inferred.

## Results

Each entry under a time is the inward contrast at port 0. The mean integrates it from 1 to 2 by trapezoids with step 0.02. The last column counts frames with triangular core winding in the central cell out of 100 samples after launch, through t = 2.

| Cells and conditions | t = 0.5 | t = 1 | t = 1.5 | t = 2 | Mean | Winding |
|---|---:|---:|---:|---:|---:|---:|
| 5, corner A012 | .168777 | .136275 | .119396 | .065770 | .124844 | 85 |
| 17, corner A012 | .168777 | .136281 | .119531 | .065775 | .124904 | 86 |
| 5, corner A012, g = 0 | 0 | 0 | 0 | 0 | 0 | 82 |
| 5, original 3+1 lifted, A012 | .170384 | .141039 | .118277 | .062649 | .125808 | 0 |
| 5, corner A012, disconnected | .175090 | .139613 | .138715 | .074187 | .136438 | 88 |
| 5, corner A013 | .018952 | .056234 | .032556 | .035592 | .041898 | 85 |

For A012 the nonlinear contrast starts at .831438 even without any current. The reference contrast stays zero. The g = 0 control retains circulating cores while its contact term vanishes. The 3+1 lift has no internal core hopping and still shows a substantial rate change. Varying the launch while keeping the probe fixed substantially changes the result, even for identical counts of winding.

At t = 1 in 17 cells, the central sensitive rate is .871584. The four first neighbors range from .996802 to .999244. The twelve second neighbors range from .999939 to .99999968. All four reported times show this shell ordering. The shift differs by direction at fixed distance, and the first shell changes when the second is added. In disconnected cells only the center shifts. These controls distinguish local load from propagation of load. The two finite shells provide no long-range force law.

## Audit

Run `node spatial33.js` to print the six trajectories at the reported times with rates and winding counts for each cell. The independent winding check unwraps the three site phases around each triangle and requires all three edge current magnitudes above 10⁻⁸. It reproduces the [isolated A012 result](FORMATION33.md) of 356 out of 400 frames. The five-cell rate changes by less than 10⁻⁹ when the sample step is halved. All runs check total power and energy at each reported time within 10⁻⁹. The [free probes](ACCELERATION33.md) test the predicted sign independently.
