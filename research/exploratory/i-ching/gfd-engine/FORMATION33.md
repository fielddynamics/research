# Study 33 · Do loops form from a real launch?

**Yes, intermittently.** In the corner model a single real A012 launch develops directed circulation on triangular faces of the initially empty core. The TIME pair alone can drive this effect. Other inputs can also do so. The phase pattern changes and the experiment does not establish a permanent vortex or spontaneous breaking of an exactly symmetric initial condition.

## Test

Run `node formation33.js`. Use [Study 31](THROAT31.md) with amplitude 0.75, unit contact strength and zero phase on the occupied tile. Measure all eight core faces after each of 400 steps of 0.02 model time. Each outward triangle uses one signed X, Y and Z site. Reverse XYZ order when an odd number of axes are negative. Face index bits 1, 2 and 4 negate X, Y and Z respectively.

On an oriented edge with hopping −1/2, J = Im(conj(qᵢ) qⱼ). Count a face when its three J values all exceed 10⁻⁸ or all fall below −10⁻⁸. The code independently checks that the sum of successive principal phase increments is +2π or −2π respectively. This detects a loop of directed current. The three flows can have different magnitudes. Winding is discrete and can change when an edge loses its phase margin. Opposite oriented windings can coexist. No continuum fluid velocity has been defined.

| Launch and core | Inputs | Frames with loops | Of final 200 | Longest same face and sign, samples | RMS cycle norm |
|---|---|---:|---:|---:|---:|
| A012 corner | Full | 356 | 181 | 45 | 0.004637 |
| A012 corner | TIME only | 272 | 140 | 51 | 0.001308 |
| A012 corner | Except TIME | 372 | 185 | 58 | 0.005366 |
| A001 corner | Full | 221 | 121 | 29 | 0.003756 |
| A001 corner | TIME only | 216 | 98 | 78 | 0.004666 |
| A001 corner | Except TIME | 220 | 108 | 33 | 0.002068 |
| A012 plain octahedron | Full | 283 | 146 | 22 | 0.002599 |
| A012 plain octahedron | TIME only | 0 | 0 | 0 | <10⁻¹² |

Input masks 15, 1 and 14 preserve respectively all core links, just the TIME pair, and all except TIME. The cuts are reciprocal and preserve surface propagation. Both six-site cores are model extensions. The closed triangles tested here are absent from the original four-coordinate Origin.

## What the signed read misses

The [Study 32](WALK32.md) Chinese Pascal shell selects the I Ching transitions Wind → Fire (word 123, A012) and Fire → Wind (213, A021) with opposite signs. With full corner links the two real launches give 356 frames each with wound faces and opposite time means of the signed current L, ±0.00120324. In contrast, Earth → Wind (011, A001) lies outside the shell. Its L vanishes to precision while local loops remain active. Earth → Earth (000, A000) has no detected loops despite final core power 0.0732.

Raising the edge threshold to 10⁻⁶ gives 352 and 270 frames for A012 corner full and TIME-only. Sampling at 0.01 gives 710 and 541 frames out of 800 at the original threshold. All measured total norm and energy drifts stayed below 10⁻⁹. The six corner RMS values agree with the phase experiment. The longest run counts sampled frames, with no guarantee between observations. A loop on one core face establishes neither through-flow between chambers nor a universal clock rate.
