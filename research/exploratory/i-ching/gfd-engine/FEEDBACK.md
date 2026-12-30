# Does unresolved detail change a source-dependent prediction?

**Yes, for this particular nonlinear model.** In a linear evolution, eliminating child detail produces memory in the retained field while leaving the isolated probe independent of a source. With the optional vacancy term, letting child detail evolve changes the source-dependent shift seen by an observer who measures only parent channels. At model time 1 this change is 7.86 times as large for a quarter-turn launch as for an in-phase launch.

## What is held fixed?

Use the 17-cell [source–probe experiment](PROBE.md), with its unit scalar source on the nearest shell at $(1,1,1)$, central scalar probe and open boundary. The scalar launch follows [Study 11](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/origin-read/origin.py). Both dynamics use the same fine Hamiltonian, [resolved links](UNFOLDING.md), unit hopping and zero depth term. The optional [Study 22 vacancy law](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/aperture-source/source.py) acts on the refined contact pairs specified in [MODEL.md](MODEL.md).

Following [Study 19](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/native-transfer/refine.py), the isometry $E$ maps each parent amplitude to four copies at half amplitude, preserving the four origin components per cell. There are 2,244 complex fine coordinates and 612 parent coordinates. With $P=EE^T$, $Q=I-P$ and $F(z)=-i(H z+N(z))$, compare

* **Full dynamics** $z'=F(z)$, measured through $E^Tz$. Initial detail $Qz(0)$ is zero and is free to develop.
* **Constrained dynamics** $a'=E^TF(Ea)$, measured through $a$. This keeps $Qz=0$ throughout. The solver projects the entire stage velocity in the lifted representation $z=Ea$, including the contact force. The engine's ordinary coarse mode switches off that force, so it would be an unsuitable nonlinear control.

Both start with the same source, or both with zero source. This differs from averaging the interface kernel. It also differs from discarding detail only at measurement time.

## Observable and controls

Let $w$ be the derivative of the solution with respect to a real infinitesimal central probe of phase $0$ or $\pi/2$. Evolve $w'=DF(z)w$ along the source trajectory and along the source-free trajectory, with the same projection as the state in the constrained case. For a contact pair $z_e$ with $r=\|z_e\|/\sqrt2$, the required real derivative is

$$
DN_e(z)w=g\frac{r}{1-r}w_e+
g\frac{\operatorname{Re}(z_e^\dagger w_e)}{2r(1-r)^2}z_e.
$$

The full derivative vanishes at an empty pair. The term involving the real inner product makes the response phase sensitive. Use the normalized axial centroid $C$ from [PROBE.md](PROBE.md), weighting each cell origin by the squared norm of the measured probe derivative in that cell. Define

$$
\Delta_F=C(E^T w_S)-C(E^T w_0),\quad
\Delta_C=C(w^C_S)-C(w^C_0),\quad
G=\Delta_F-\Delta_C.
$$

Here $w^C$ is in parent coordinates. This comparison uses the same detector in each run. The additional column below uses all coordinates as in v4 to show how the readout alone can change the centroid.

For $g=0$, the retained propagator includes the [history effect of child motion](FIELDS.md). Its source-free field gap $\|E^Tw_0-w^C_0\|$ peaks at 0.6263. Nevertheless the source has no effect on either probe field by linear superposition. This is exact in the tangent solver, with a separate finite-perturbation test below.

## Results

At $g=1$ and time 1, in raw model distances, positive points toward the initial source.

| Probe phase | All coordinates, full | Retained, full $\Delta_F$ | Constrained $\Delta_C$ | Difference $G$ |
|---|---:|---:|---:|---:|
| 0° | −6.14246 × 10⁻⁵ | −1.08301 × 10⁻⁴ | −8.70977 × 10⁻⁵ | −2.12029 × 10⁻⁵ |
| 90° | −6.96159 × 10⁻⁵ | −2.47941 × 10⁻⁴ | −8.12790 × 10⁻⁵ | −1.66662 × 10⁻⁴ |

The largest sampled absolute gap over both phases and times is 2.697 × 10⁻⁴. Truncating to five cells changes the time-1 gaps to −1.93499 × 10⁻⁵ and −1.72006 × 10⁻⁴. The effect depends on the open boundary. It combines changes in the evolving source background with changes in probe propagation. It does not isolate a unique nonlinear memory kernel, establish a force law or calibrate physical units.

## Reproduction

Run these commands in the engine folder.

    node feedback_test.js
    OPENBLAS_NUM_THREADS=1 python -B feedback.py
    node -e "console.log(JSON.stringify(require('./feedback').trace()))"

* The live JS solver uses classical RK4 with step 1/320 and reports 41 samples. Halving the step changed $G$ by less than 2.6 × 10⁻¹² across phases and times. The source norm squared drifted by less than 1.2 × 10⁻¹⁰. Tests check vanishing source effects at zero hopping, tetrahedral relabeling and the open boundary.
* The Python check uses the independently constructed matrix from the v4 audit, explicitly builds $E$, and advances the constrained equations in 612 coordinates with SciPy DOP853. It uses signed finite probes of size 10⁻⁵ in each phase, with and without the source. Across 41 times and both phases, linear source-induced field changes stayed below 5 × 10⁻¹¹. At $g=1$ the largest discrepancy in $G$ from the tangent calculation was below 1.8 × 10⁻¹¹. The non-centroid field norms were more sensitive to finite probe size and agreed within 7 × 10⁻⁸.
