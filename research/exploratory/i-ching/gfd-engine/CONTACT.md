# The optional vacancy law changes the minimum

For arbitrary input fields, preserving **parent histories alone** needs 130 complex amplitudes for one nonlinear cell, 260 for a uniform pair and all 264 for a resolved pair. The numbers happen to equal the linear minima for parents plus mean currents. The discarded directions differ.

These statements use the [refined GFD64 equations](MODEL.md) with unit hopping and zero depth. They apply to every fixed positive g in the engine's range wherever the solution remains below capacity. The linear limit g = 0 is covered by [RANKS.md](RANKS.md). The assignment of the Study 22 contact law to the refined chambers is an explicit model hypothesis.

## Proof

Let T extract the coordinates involved in the disjoint nonlinear pairs. For a pair v define

    r = ‖v‖ / √2,     N(v) = g r v / (1 − r).

Every contact pair uses two distinct omitted faces at fixed channel and child. Consequently the pair's two amplitudes map to distinct parents. The parent map P is injective on vectors supported on a **single** pair.

Suppose a complex-linear encoder discards a direction d. For any small ε the initial fields εz and ε(z+d) must produce identical parent histories whenever both are in the domain. As N is of order ‖z‖² near zero, divide the parent equality by ε and take ε to zero at each fixed time. This gives P exp(−itH)d = 0. Thus d lies in the linear invisible space D, and in particular P H d = 0.

Now compare the initial parent velocities for a small discarded vector d, rescaled if necessary. For any sufficiently small initial z the equality requires

    P [N(z+d) − N(z)] = 0.

Subtract the z = 0 identity. Set z equal to the component of d on one pair, zero elsewhere. All other pairs cancel. On the chosen pair with component v, the residual is N(2v) − 2N(v). For 0 < r < 1/2 and g > 0 the radial multiplier is strictly increasing, so the residual is nonzero whenever v is nonzero. Injectivity on this pair implies v = 0. Repeat for all pairs. Every omitted direction must belong to D ∩ ker T.

The exact [rank program](ranks.py) constructs this intersection. Its dimensions for one cell, a uniform pair and a resolved pair are 2, 4 and 0. All surviving directions satisfy Hd = 5d. Hence the intersection is invariant. If a trajectory is shifted by exp(−5it)d, the contacts remain unchanged and the shift solves the linear part exactly. Every omitted direction therefore leaves the parent trajectory unchanged for all times in the domain. This proves sufficiency and necessity.

The equal and opposite Pascal signs both occupy contact tiles. Neither lies in this omitted space. Conversely, a direction invisible to the contacts can matter to an instantaneous loop current. If **all instantaneous currents** must be preserved, take the same small-amplitude limit in the quadratic current equality after dividing by ε². The [linear obstruction](RANKS.md) requires the entire field even for positive g. This finite-time argument does not exchange a small-amplitude limit with an infinite-time average.

## Implementation and control

`Reduction.contact({count:1,g:1})` builds an orthonormal basis for the visible modes plus the projection of the contact axes into D. It exposes encode, decode, step and read. The solver stores the reduced coordinates between steps. It lifts them into the full engine's adaptive integrator for each interval and projects back. The compressed subspace is invariant because its orthogonal complement consists of contact-free eigenvectors. This is a state reduction with full-sized numerical work arrays.

Open **Model comparison → Vacancy law**. At g = 1 the isolated launch mixes equal power in the TetB contrast and the opposite Pascal combination. Over 81 samples through time 4 the 130-coordinate solver gives peak parent vector error below 2 × 10⁻¹². Starting the nonlinear solver after removing **all** linear invisible modes gives a peak error of approximately 0.125. Both calculations keep the contact force and avoid renormalization.

Run `python -B contact_audit.py` to compare with an independent SciPy DOP853 integration of full complex fields at g = 1.25. It checks both the discarded component and the predicted parent read at six times through t = 3. The maximum observed discrepancy across the single cell, uniform pair on port 2 and resolved pair on port 3 was below 5 × 10⁻¹².
