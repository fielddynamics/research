# Two matched travelling probes at a localized source

At time 0.5, two inward-moving probes have **opposite excess axial accelerations** around a stationary signed Pascal field. Their centroid shifts are both inward at that instant. A strong oscillatory response of the field can produce a large second derivative of a small displacement.

## Matching the launches

Use the unforced [localized solution](PERSISTENT.md) at frequency $\mu=48$, contact strength and hopping both one, on a 17-cell diamond ball. Central B carries the alternating 24-word Yang Hui pattern in the six-line register. The stationary solution includes the small tails on the other cells. Each run starts from the same source profile.

Repeat the [earlier moving-packet test](EQUIVALENCE.md) with a unit perturbation $(e_{1,i}-\mathrm{i}e_{5,j})/\sqrt2$. The two probes use local tile indices $(100,6)$ and $(103,54)$, counting from zero. These labels identify two links, each with hopping $-2/3$ and diagonal energy 1 at both ends. Each probe occupies the same two cells and puts half its power on one contact tile in each. Their isolated linear energies are one. The axis points from the center toward cell 5. Both initial centroids are $3/\sqrt2$ and their axial velocities are $-2\sqrt2/3$ in model units. The carrier changes the subsequent interaction energy according to the chosen tiles.

## Measurement

Write the stationary field as $z\exp(-\mathrm{i}\mu t)$ with real $z$. In that rotating frame evolve the real and imaginary parts of the perturbation by $\dot a=Bb$, $\dot b=-Aa$ with the native phase and amplitude operators. Compare each probe with its own free linear evolution on the same graph. The frame phase drops out of the power. At each time let $n$ be the total perturbation power, $m$ its first axial moment and $X=m/n$. Differentiate twice using the evolution operator,

$$
\ddot X=(\ddot m-X\ddot n-2\dot X\dot n)/n.
$$

The correction terms matter because the tangent power can change during evolution. The reported quantities subtract the corresponding free value. Positive is outward.

| Quantity at time 0.5 | Probe A | Probe B |
|---|---:|---:|
| Centroid shift, 17 cells | −0.00404887 | −0.000013225 |
| Tangent power, 17 cells | 1.00212718 | 1.00000662 |
| Excess acceleration, 17 cells | +7.26028205 | −0.12890525 |
| Excess acceleration, 41 cells | +7.26030026 | −0.12890434 |
| Excess acceleration, 83 cells | +7.26030026 | −0.12890434 |

The sign difference survives moving the open boundary. On 17 cells at time 0.4, A has negative excess acceleration and B positive. The rapid sign changes and the dependence on the internal preparation prevent reading a universal attraction from one snapshot.

## Controls

The unmodified JavaScript solver evolves the full nonlinear fields from $z\pm\epsilon w$, takes their complex difference divided by $2\epsilon$, and measures the same normalized centroid against an equal-amplitude free probe. At $\epsilon=10^{-5}$ both measured accelerations agree with Python's tangent results to within $2\times10^{-5}$. The test repeats at $10^{-4}$ and tightens the Python tolerance tenfold.

Changing the initial phase of both probes by a quarter turn while holding the source phase fixed preserves their vacuum motion. Their excess accelerations at 0.5 become −7.33538 and +0.12303. Both signs reverse. A phase-independent force cannot explain this component of the signal.

The small stationary tails give the original probes different initial overlaps with the source. A second matched test uses links (100,6) and (70,36), adding their respective reflected copies (116,7) and (71,52) with equal weight before normalization. Exchanging tetrahedral labels 2 and 3 fixes the launch sites and reverses the signed source. The even probes are therefore orthogonal to the source. Both have isolated linear energy zero because the two tiles of one contact interact in each probe. The centroid and velocity still match. Their excess accelerations at 0.35 are approximately −3.990 and +0.0191. At 0.5 the two values are +34.35 and +0.1113.

The observable is a normalized field centroid. Exchange with the carrier and changes of shape can move it. This test rules out a universal instantaneous acceleration for these preparations. It leaves open the motion of a narrow-band packet averaged over many carrier cycles and does not establish a force law for material bodies.

Run **OPENBLAS_NUM_THREADS=1 python -B probe17.py** for the audit.
