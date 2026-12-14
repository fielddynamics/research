# Compression in TetB · Five exploratory tests

[Illustrated report](Tetrix-compression.pdf) · [Original plan](PLAN.md) · [Mass scores](05-masses/scores.csv) · [Eleven individual cases](05-masses/named_errors.csv) · [Run all tests](run.sh)

**Finding.** The geometric model singles out 192 when the lower layers must finish first. A compressible vacancy model starts at the base under a downward potential, yet allows upper regions to fill before the lower ones close. Both findings follow from their assumptions. The experiments do not establish an actual nuclear packing order or threshold for decay.

## 1 · Height and the coupling trace

**Question.** Does the geometry fix the eight steps or just permit them?

A surviving level-d tetrahedron has a base-four word of length d. The axis joins a chosen tip to its opposite face. In normalized height the contractions are y → (y + [digit = tip])/2. The initial centroid is at 1/4. Thus the center of each child and the void removed in its next subdivision has height (j + 1/4)/2ᵈ, where j encodes tip matches, most significant digit first. The distance from the tip cell in the contact graph is 2ᵈ−1−j. We tested 349,520 distances at depths 1 through 8 across all four tips. A separate vertex construction recovers all 126 depth-three edges.

At depth three there are eight intervals and nine boundaries. The map f = 13 + 8y sends those boundaries to 13 through 21 and the centers to 13.25 through 20.25. The cubic 17 + 4(2y−1)³ preserves both ends and the midpoint while spacing the layers differently. Uniform spacing in f requires the affine assumption.

The cyclic rotation fixes the tip and groups the other 63 centers into triplets. The polynomial for triplets at height h measured from the tip is

    P(z,u;s) = uz + suz²(1+3uz) + uz⁴(1+3uz)(1+3uz²).

Here z records h, u counts digits different from the tip and s weights the middle group. Choose one representative for the leading nonzero digit, then allow each lower digit to be zero or any of three other symbols. Thus P(1,1;s)=1+4s+16 counts weighted triplets. The full center count is 1+3P(1,1;1)=64. The affine height map is an additional choice. Neither the trace nor the polynomial specifies the order within ties.

[All axes](01-height/axes.csv) · [Layer counts](01-height/layers.csv) · [Coordinates](01-height/addresses.csv)

## 2 · Equilibrium under compression

**Question.** Must a field entering near the tip leave the upper region empty until the load reaches 192?

We solve for 64 continuous reservoir fractions q with 0 ≤ q < 1 and sum q = A/4. The load A is a dimensionless count until the empirical trial. On the contact graph with Laplacian L use

    W(q) = −q − log(1−q)
    E(q) = Vᵀq + k ΣW(qᵢ) + (g/2) qᵀLq.

Each independent snapshot minimizes E. The entrance specifies no equilibrium force by itself. V increases by one per layer in the main model. Set k = g = 1 as a scale choice. The Hessian k diag((1−q)⁻²) + gL is positive definite for k > 0 and g ≥ 0. A unique minimizer exists for 0 ≤ A < 256 by strict convexity and divergence at the upper boundary. At active sites V + kq/(1−q) + gLq equals the common multiplier λ. At empty sites it is at least λ. The script checks stationarity, dual feasibility, total load and monotonicity for all 255 positive integer loads and eight parameter choices. The derivative dE*/dA equals λ/4.

**Exact obstruction.** At A = 192 the sum is 48. Partition the 64 centers into the 48 below half height and the 16 above. Then

    Σ_upper qᵢ = Σ_lower (1−qᵢ) > 0.

Every finite-energy profile has a positive upper load. This is independent of graph strength, direction, and the scale of the finite potential. A perfectly sharp front at 192 requires a different law, a singular limit, or discrete occupancy. A=256 has no finite energy in this model.

With g = 0 the local solution is qᵢ = (λ−Vᵢ)₊ / [k+(λ−Vᵢ)₊]. The pressure at the fifth layer is λ=4. Its opening load is

    4 [27·4/(k+4) + 9·3/(k+3) + 9·2/(k+2) + 3/(k+1)].

This gives 143.4 at k=1, approaching 192 from below as k tends to zero. The first integer load with activity above half height is 144. Contact smoothing brings it down to 137. At 192 the unit model puts 160.3575 units below and 31.6425 above. The final tip becomes active at 197. Uniform potential gives uniform fill, by Jensen's inequality. Reversing the gradient fills the tip first.

[Snapshots and pressure](02-packing/equilibria.csv) · [Local opening thresholds](02-packing/openings.csv) · [Profiles](02-packing/state.npz)

## 3 · A geometric selection rule and its limits

**Question.** Is 192 the narrowest path to the tip?

Use c crossing edges, N sites and m occupied sites. Define the balanced cut as c(1/m + 1/(N−m)). This is the graph RatioCut objective. Edge counts and effective resistances are distinct quantities. A graph edge represents an assumed channel. Touching points in an ideal fractal supply no ordinary fluid conductance on their own.

**Result for the unrestricted graph.** At depth d ≥ 1, the minimum balanced cut is 16/N. Exactly the nonempty proper unions of first-level blocks attain it.

*Proof.* At depth one the graph is complete on four vertices. At greater depth the four child copies have one connecting edge per pair. If every child is full or empty, selecting p full children gives c=p(4−p) and m=pN/4, yielding equality. A mixed child already costs at least three internal edges by induction. Two mixed children cost at least six. If only one child is mixed and total cost is three, there are no crossing links between children. The other three children must be identical in occupancy. Consequently m is strictly less than N/4 or strictly greater than 3N/4. Such cuts have value greater than 16/N. For c ≥ 4 use m(N−m) ≤ N²/4. Equality requires c=4 and m=N/2. A single mixed child gives a total strictly between consecutive multiples of N/4 and cannot realize N/2. This also proves the minimum nonzero edge count is three. The independent state enumeration checks all cuts costing at most four through depth four.

On 64 centers the unrestricted optimal occupancies are 16, 32 and 48, representing 64, 128 and 192 slots. Strict broad-face-first order forces three lower blocks to start together and finish together before the fourth starts. Only their union is an intermediate optimum. The tied-fill recursion computes minimum and maximum cuts at each m by storing occupied tip masks and combining child counts. It checks each multiplicity against the appropriate binomial coefficient. At 128 slots the height rule gives 17 crossing links. At 192 every tie is resolved and three links cross.

**Transport.** Hold all 27 base centers at one potential and the tip at ground. Normalize to unit current. The effective resistance is exactly 77/54. The boundaries at 192, 240 and 252 each dissipate 18/77 of total power. The first boundary dissipates 2/77. The remaining power includes within-layer currents. Using conductances (1−qᵢ)(1−qⱼ) instead makes the resistance increase continuously around 192. This choice represents reduced mobility with filling. It is a hypothesis.

[All tied cuts](03-transport/discrete.csv) · [Unrestricted certificates](03-transport/all_small_cuts.csv) · [Interfaces](03-transport/boundaries.csv) · [Resistance by load](03-transport/flow.csv)

## 4 · Two distinct resonant experiments

**Question.** Does a readout of the complete hierarchy determine an energy?

The archived 15-site modules, pulsed from fine to coarse and back, reproduce the relative echo +,−,+ at depth three. Its invariant trace is 13, the unchanged return gives 21, and the average gives 17. At depth four the traces are −51, 85 and 17 respectively. The single common mode and three differences per void retain all 1 + 3×85 = 256 amplitudes. The Haar-style recursive transform on siblings is distinct from the full Walsh tensor product. The timed pulse circuit and the reduced energy model use different dynamics.

For the new trial, give each of 85 voids one real oscillator with unit mass. Put unit springs between each parent and its four children and between contacts among the 64 newest nodes. The stiffness matrix K adds diagonal W″ at each node's mean descendant occupancy. This is a model of frozen, small deviations. It omits microscopic vortex phases and physical frequency calibration. The spectrum is positive. For a drive b equal to q on the 64 newest nodes and zero elsewhere, minimizing (1/2)xᵀKx−bᵀx gives a dimensionless relaxation magnitude bᵀK⁻¹b/2. Direct solves and modal sums agree. At saturation all stiffnesses diverge and this magnitude has the limiting value zero. The base profile peaks in relaxation work at 116. The unforced eigenfrequencies are dimensionless. We do not identify them with MeV.

**A conditional match.** The Stage VII flywheel's unit-drive vector (5,15,−4) has metric norm squared 616 and inner weight 16, giving 2/77. At depth three, 27 identical base currents contribute (1/27)/(77/54)=2/77. The resistance checks compare sparse solves to the recurrence R_d = R_(d−1)/3 + 1/3 + (2/3)[(3/2)^(d−1)−1] through depth six. The depth-three value and shares are independently solved with exact rational arithmetic. Doubling the 27 base resistances adds 1/27 to the resistance and changes that share to 4/79. Changing the flywheel drive also changes its fraction. No common dynamical origin follows from the equality.

[Pulse checks](04-resonance/clock/echo.csv) · [Spectrum](04-resonance/modes.csv) · [Work](04-resonance/summary.csv) · [Depth comparison](04-resonance/bridge.csv)

## 5 · Measured-neighbor benchmark

**Question.** Do those energy features improve estimates on the same AME mass cells?

Use D=B(Z,N)−B(Z−2,N)−B(Z,N−2)+B(Z−2,N−2). The error in D equals the error in total binding reconstructed with three measured neighbors. No model here predicts absolute nuclear masses independently. The main targets use the archived step-two selection. The later evaluation includes reversed steps when necessary.

The main benchmark reproduces the archived smooth and completed scores with a 256 cutoff, 1,728 targets held out by proton and neutron bands, and 46 later AME2020 targets with 1,911 AME2016 training cells. Ten-number test bands have a lower four-number exclusion buffer. The raw energy comparison uses 1,726 targets because E diverges at 256. Each comparison refits on its own eligible training set. We fit symmetry and absolute neutron excess by least absolute deviations, then fit shell sharing, constant and one feature to the residual. The mixed differences of all features are taken before regression. A plus_ prefix adds the feature to the completed model. These coefficients are fitted, and feature scales are dimensionless.

| Feature replacing completed response | By Z | By N | Later 46 |
|---|---:|---:|---:|
| Earlier completed response | 0.247449 | 0.245311 | 0.380896 |
| Relaxation work | 0.268277 | 0.267903 | 0.404497 |
| Work × I² | 0.241444 | 0.241043 | 0.395638 |
| Reversed work × I² | 0.235801 | 0.237801 | 0.388553 |
| Flat work × I² | 0.250952 | 0.248570 | 0.385696 |
| Surface symmetry | 0.240850 | 0.242981 | 0.357834 |

Here I=(N−Z)/A. Multiplying the drive by I gives the energy factor I². This is an imposed composition dependence, with no independent routing of proton and neutron amplitudes. The controls added after examining initial scores use I², [x(1−x)]² I² with x=A/256, and (N−Z)²/A^(4/3). The surface symmetry control rivals the proposed geometry. All quoted MAEs are in MeV per target. Repeated comparisons and band overlap outside individual splits limit inference.

The lower-first work × I² saved 6.005 keV by Z, winning 971 cases. The descriptive 95% range from resampling whole held-out bands was −8.35 to +20.70 keV. The reversed advantage also includes zero. Later the lower-first trial lost 14.742 keV. Omitting O-11 for sensitivity alone reverses the later advantage of the I²-only and surface symmetry controls. Keep all later observations for the primary result.

[Full table](05-masses/scores.csv) · [Fold coefficients](05-masses/fits.csv) · [Paired comparisons](05-masses/paired.csv) · [Influence](05-masses/influence.csv) · [Eleven probes](05-masses/named_errors.csv)

In the errors files the named model columns are signed prediction minus observation. The additional named cases use proton-band exclusion and reverse individual steps if needed. He-4 and Be-8 share the same four masses. Cases marked False under in_primary are supplemental only. The isolated oxygen error worsens while zinc improves. The data do not establish a preferred physical orientation. A future discriminator should specify species placement before examining a new set of observations.

## Reproduction

Run sh run.sh from the extracted package using Python 3.10+, NumPy, SciPy, SymPy and Matplotlib. Keep assertions enabled. The script replays the previous models from [archived inputs](reference/README.md), checks the clock and graph calculations, recomputes scores and produces the PDF and PNGs. The main results start from the earlier frozen response surfaces. The [source mass tables](reference/studies/tetrix-mev/SOURCES.md) and archived [Tetrix research](https://github.com/fielddynamics/research/tree/de55888b500e9cfaf252e9de68e719ff66b5099f/research/nuclear/tetrix-archive) give provenance. The Stage VII matrix comes from [the flywheel closure audit](https://github.com/fielddynamics/research/tree/main/research/hadamard-null-cone-vortex-flywheel/closure-audit).
