# Which part of the transfer takes longer?

Tripling a real A012 launch amplitude makes the receiving chamber reach its first power peak **earlier**, while the first positive pulse of core-to-B current ends **later**. The two changes persist in the original 3+1 dynamics with no octahedral bonds.

## What is timed

One cell starts empty except for a single real tile in chamber A. The 16 × 4 addresses in B receive power through both the 96 direct chamber links and the shared core, as in [Study 30](THROAT30.md). The Hamiltonian couplings and contact law are unchanged. Let P_B be the sum of squared amplitudes in B. Then

    dP_B/dt = J(A → B) + J(core → B).

The first positive-to-negative crossing of this sum locates the first peak of P_B (arrival). The same crossing criterion applied to the core term alone locates the end of its first resolved positive pulse (coreTurn). For A012 the core initially receives power from B, so this pulse comes after an initial reverse flow. Both events are phase invariant. They provide operational transfer times. Neither requires an externally imposed read schedule, and neither proves full state recurrence or completion of a field snapshot.

## Results in model units

| Launch | Core | Amplitude | First B peak | Second B peak | Core turn |
|---|---|---:|---:|---:|---:|
| A012 | Corner | 0.375 | 0.433996 | 1.559654 | 1.724966 |
| A012 | Corner | 0.750 | 0.429840 | 1.546465 | 1.752719 |
| A012 | Corner | 1.125 | 0.423074 | 1.508578 | 1.785671 |
| A001 | Corner | 0.375 | 0.280733 | 0.631400 | 0.489737 |
| A001 | Corner | 0.750 | 0.281868 | 0.633121 | 0.494301 |
| A001 | Corner | 1.125 | 0.283300 | 0.635364 | 0.500691 |
| A012 | Lift | 0.375 | 0.434419 | 1.570330 | 1.728266 |
| A012 | Lift | 1.125 | 0.423422 | 1.530263 | 1.818041 |

All table rows use g = 1. The amplitude sweep changes initial power by a factor of nine. It changes excitation and energy together, without assigning any information or entropy cost. At g = 0 both launches retain their respective event times under the same amplitude change. The original dynamics embedded by [Lift](TRANSFER31.md) have zero core bond current. The A012 trends survive, ruling out any requirement for that particular circulation.

The [I Ching and Chinese Pascal atlas](WALK32.md) places A012 and A013 on the signed shell, with opposite signs. At amplitude 0.75 the corner model gives signed core current per initial power of approximately +0.000500 and −0.000500 respectively at t = 0.5. Both B peaks and both core turns coincide across this reflection. A001 lies off the shell and its first B peak moves later at higher power. These tests constrain a universal rescaling of the observed event times. They do not determine how an independent passive clock would respond to a fixed source.

## Reproduction

Run `node registration33.js` for the 17 rows and assertions. Observations span 0 to 8 every 0.02 model units. Detected sign crossings are refined on an independent state copy by 29 bisections. Both B maxima are checked against powers 0.0001 before and after each event. Halving the observation step in both 0.75 corner references changes the recorded times by less than 10⁻⁸. Events shorter than the sampling interval could be missed. The RMS cycle norm uses the 400 positive sample times, divided by initial power. The code checks norm and energy at the end of each run.
