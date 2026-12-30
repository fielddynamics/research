# What does the octahedral core add?

**In the six-axis engine a real pulse on A001 produces measurable circulation inside the octahedron. The adjacent central pulse A000 produces surface winding and core through-flow with essentially zero core circulation.** Both have power six. Their launch energies differ. Numerical stationary solutions also sustain core currents, with opposite responses to an imposed change in link strength. The closure calculation in Paper IV gives a close mass estimate under its assumptions. It cannot choose between these dynamics.

Open **GFD-Core-Lab.html** or **Experiments → Core lab** in the full Field Lab. Drag the octahedron to turn it. **Inspect t = 1** starts the selected preparation from zero and stops at one. **Run** resumes the same state. **Run a closed field** prepares one of the computed two-cell stationary states. **Try the sign swap** selects two cells with the corner coupling and pauses at time one. Choose Signed shell and inspect time one to compare. State files for the six-axis models resume in Core lab. The parent session stays separate.

## How the core is integrated

The cell retains all 16 subchannels on each of four faces in each tetrahedron. In the original 132-coordinate model the remaining four coordinates are one scalar and a three-vector. In the 134-coordinate model six complex amplitudes at the signed unit axes replace the four Origin coordinates. A projection reconstructs the original four. This avoids counting the same components twice. Both models use the same surface matrix, contact pairs, intercell overlap operator and time integrator.

Write $s$ for surface amplitudes, $q$ for axial amplitudes, $W$ for the original four-row read and $A$ for octahedral adjacency. On each cell the added terms obey

$$
i\dot s=S s+N_g(s)+B^Tq+\text{intercell terms},\qquad
i\dot q=B s+K q.
$$

The new coupling is reciprocal. Power is conserved by Hermiticity. The surface and core both change at every solver stage. The display measures the state after the step. It supplies no repeated read, reset or external drive to the solver. The matrix $U$ has rows $(1/\sqrt6,\pm e_i/\sqrt2)$ for the three axes. It obeys $U^TU=I_4$. The orthogonal complement $Q=I_6-UU^T$ has rank two.

| Variant | Read $B$ | Internal $K$ | Question |
| --- | --- | --- | --- |
| Original | $W$ | 0 | Reference with four Origin components |
| Six-axis control | $UW$ | 0 | Does changing coordinates alone change dynamics? |
| Octahedron | $UW$ | $I-A/2$ | What changes with twelve active core bonds? |
| Octahedron + corners | $UW+QJ$ | $I-A/2$ | Can a tile's axial incidence excite two additional modes? |

The internal block comes from the [GFD return model](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/proofs/hadamard-vortex-return). The six-axis read is a proposed integration with the resolved field. $J$ records which medial child touches which axial vertex. Unit strength for $QJ$ is an explicit experimental choice. The six-axis control reproduces the original model exactly on the embedded subspace. The twelve-bond block changes its frequency response. Neither the twelve bonds nor the geometry alone require the additional corner interaction.

## Six investigations and their controls

| Study | Discriminating result |
| --- | --- |
| [Core transmission](TRANSFER31.md) | The two extra modes stay empty under $UW$ from a surface launch. The corner coupling excites them. For the linear problem the reconstructed 3+1 record can miss the effect for all time. At unit contact, the A001 records differ by 0.0322675 at time one. |
| [Cube, void and tile reads](VOID31.md) | Half the volume is exterior to both tetrahedra. Every axial projection still covers the whole square. The 24 maximal Chinese Pascal addresses per chamber are exactly two hops from the core. |
| [TIME interventions](THROAT31.md) | Removing TIME-to-core bonds leaves circulation. With only TIME bonds, A001 gives zero cycle current in the octahedron and a nonzero current in the corner model. |
| [Intercell transfer](PAIR31.md) | The oriented shell sends power across a link with both cores silent. Swapping two signs preserves all initial powers and parent sums while exciting a receiver cycle in the corner model. |
| [Stationary fields and force](FORCE31.md) | Equal-power fields with the same direction of core current have opposite energy derivatives with respect to link strength. The proposed common force fails this test. |
| [Paper IV](PAPER31.md) | With the paper's frame correction, boundary gain and $H=70$, the mass falls 0.10032% below the stated reference. The quoted uncertainty on $H$ allows much larger changes. |

## Continuous measurement

The arrows show signed bond currents. A large one-way transfer can fill a site without circulating. For the twelve oriented edges let $D$ be the edge-by-vertex difference matrix. The cycle norm is

$$
 C=\|(I-DD^+)J_{\mathrm{edge}}\|_2.
$$

The seven-dimensional cycle subspace contains flows with zero net divergence at each axial vertex. The monitor uses the two nonzero eigenvalues of the graph Laplacian to remove the gradient. An independent Python calculation uses a pseudoinverse. When the two extra modes are empty, $C$ equals half the magnitude of the reconstructed Origin vector polarization. With the additional coupling this becomes a lower bound. This norm carries no handedness. The signed currents, surface winding and TIME fluxes are retained separately.

Eight free runs used unit contact and zero depth penalty. A000 and A001 differ by one child and have energies 18 and 6 respectively. Each CSV has 8,001 rows spaced by 0.01 through time 80. Counts use the first 8,000 instants. The endpoint contributes to maxima. Surface counts require a directed loop with reliable nonzero winding. Core counts require $C>10^{-8}$.

| Launch | Core law | Surface winding count | Core cycle count | Peak cycle norm | Peak power in extra modes |
| --- | --- | ---: | ---: | ---: | ---: |
| A000 | Original or six-axis control | 2,605 | no bonds | — | — |
| A001 | Original or six-axis control | 7,746 | no bonds | — | — |
| A000 | Octahedron | 2,315 | 0 | below $3\times10^{-15}$ | below $10^{-28}$ |
| A000 | Corner | 2,315 | 0 | below $3\times10^{-15}$ | below $10^{-28}$ |
| A001 | Octahedron | 7,828 | 7,999 | 0.13937 | below $10^{-28}$ |
| A001 | Corner | 7,718 | 7,999 | 0.10446 | 0.32379 |

All four runs with axial bonds were repeated with steps of 0.005 at the same observation times. Neither the positive and negative winding counts nor the cycle threshold classifications changed. The largest absolute difference in the checked continuous measurements was below $4.3\times10^{-9}$. Across all original runs the maximum power drift was below $1.4\times10^{-13}$ and energy drift below $3.6\times10^{-8}$. Sampled recurrence does not prove stability between observations. A graph current alone cannot establish a continuous material vortex in three-dimensional space.

## Which field is closed?

With the full force $F$ including both chambers, the entire core and active neighbors, the [stationary shape criterion](CLOSURE29.md) is

$$
 \rho=\min_{\mu\in\mathbb R}\frac{\|F(z)-\mu z\|}{\|z\|}=0.
$$

The two A001 pulse runs circulate while their shape evolves. The four prepared stationary solutions have small numerical residual and nonzero cycle current simultaneously. The solver provides no dissipative rule selecting those states from a generic launch. The current field has no separate vacuum degrees of freedom in the half cube outside the tetrahedra. Geometric enclosure, power, the first order at which a read responds and stationary shape are distinct.

## Can the electron mass test the mechanism?

Paper IV uses the ratio between a frame factor and boundary amplification. Its input $H$ is an observed Hubble rate. The cube geometry supplies several possible ratios. The square-to-disc projection yields $4/\pi$, whereas the projected octahedron has area 2 in that same square of area 4. A geometric match leaves open which screen is sampled, whether to take a square root and why gravity should multiply by sixteen. The largest short-time coefficient of core power per unit surface power is eight in every variant. It is dimensionless in this model and has no established conversion to gravitational gain.

The sharper test available now uses $(A001-A002)/\sqrt{2}$. The four-component channel cancels exactly at launch. The corner law predicts a core power coefficient of $1/2$ multiplying $t^2$, while the other variants predict zero for that coefficient. This is a reproducible difference between model laws. Selecting the physical law requires an independent observable. A future mass test would have to specify a translation from simulated boundary response to acceleration before inspecting the mass target.

## Reproduction

The archive includes the source, offline apps, numerical tests, six study outputs, CSV traces and audit logs. Commands run from the extracted directory. The full time sweep can be recomputed with python -B window31.py. To check the stored traces instead, use the following commands.

    export OPENBLAS_NUM_THREADS=1
    node core31_test.js
    python -B transfer31.py
    python -B void31.py
    python -B paper31.py
    node throat31.js
    node pair31.js
    python -B force31.py
    python -B window31.py --from-runs evidence
    node convergence31.js evidence
    node observe31.js oct off 400 .01 1 1 > trial.csv
    python -B bundle.py
    python -B core31_browser_test.py
    python -B axial31_browser_test.py

The CLI arguments are model, seed, intervals, interval size, cell count, contact strength and optional port. Seeds base and off select A000 and A001. Transfer and swap use lowercase names. Observe31.read(e) measures an existing engine without evolving it. Observe31.watch(e, steps, dt) advances the same field. Core31.restore(snapshot) restores the six-axis model, time and complex state. The browser buffers the latest 10,001 samples and pauses when hidden. The completed experiment files cover finite time windows. There is no unattended background process.
