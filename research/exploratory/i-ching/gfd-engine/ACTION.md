# What does optimal field closure select?

**GFD Field Lab 11 · Six studies of the resolved cell**

The native real-time action has no minimum. The isolated linear cell does have a sharp geometric result. Among periodic fields, the least path length per unit swing of chamber power is **π**. The only fields attaining this efficiency lie in the two modes built from the 24 signed Pascal addresses. A full transfer is the largest swing in that family.

This distinguishes the **initial field** from a **number measured along its orbit**. In the full exchange, start in chamber B with the recovered pattern of positive, negative and zero amplitudes. π measures the length of its return path after removing global phase. It also equals the geometric phase modulo a full turn in that case. The two measurements separate when contact forces are enabled.

Open **GFD-Action.html** to compare the four objectives. In **Hadamard-Field-Lab.html** choose **Experiments → Optimal closure** for raw samples and export. These are dimensionless mathematical results for the engine.

## One comparison that changes the answer

A ray is a field shape up to global phase at fixed total power. Let $L$ be its Fubini–Study length, using the horizontal part of the velocity of a unit vector. Let $D$ be the maximum minus the minimum of the fraction of total power in A during one cycle. Over all linear periodic rays with $D>0$,

$$ L\geq\pi D. $$

The inequality follows from phase recurrence in any finite unitary system. The GFD-specific question is which modes can meet it. The [independent equality proof](ACTION_AUDIT.md) uses a reflection of all 132 coordinates, including the origins. Stacking three necessary conditions gives rank at least 130. The two surviving directions have energies 1 and 5. Their spatial signs are exactly the alternating Yang Hui pattern.

| Quantity minimized | Result in the isolated cell |
|---|---|
| Real-time action over admissible paths | Unbounded below, even at fixed endpoints and power. All linear solutions give zero. |
| Energy at total power 6 | At zero contact the minimum is −55.580223. The field has constant chamber powers and zero signed projection. |
| Length of any moving periodic ray | Infimum zero as the swing shrinks. |
| Length per unit swing $L/D$ | Minimum π. Every moving mixture of the two signed modes ties. |
| Length per squared swing $L/D^2$ | Minimum π. Only complete signed exchange, up to phase and choice of time origin. |
| Length with complete B to A transfer and return required | Minimum π, with one possible launch direction in B. |

The last four rows use the isolated linear Hamiltonian at zero depth penalty. Changing the metric convention rescales all lengths. Dividing by the squared swing rewards larger signals. More generally *any* exponent greater than one selects complete exchange. The engine supplies no preference for that exponent.

For instance, assigning 10% of the power to the odd mode gives $D=0.6$ and $L=1.884955592$. Assigning 50% gives $D=1$ and $L=3.141592654$. Both cost the same per unit swing. Minimizing energy instead removes the oscillation. This is why an energy search alone cannot produce the proposed clock.

## A calculation with the target removed

The engine uses 16 subchannels on each of four faces, with two independent chamber amplitudes per address and four shared origin components. The physical time stepper is unchanged. The calculation in [action.js](action.js) proceeds as follows.

1. Read the two diagonal chamber blocks $A,B$, cross block $V$ and origin blocks $P,Q$ from the assembled Hamiltonian. A shortest full exchange must satisfy $Xb=0$ and $Bb=Eb$ with $X$ formed by stacking $Q,PV,AV-VB$.
2. Stack $X B^j$ for $j=0,1,2,3$. Numerical ranks are 38, 57, 60, 63. Recover the single remaining launch direction and check the block equations directly. A [separate exact calculation](TRANSFER_OPT.md) splits by the singular values of the cross block.
3. Launch that direction at power 6. Bracket current reversals, refine the event times by bisection, verify both full transfer and return to the same ray, then integrate the projected speed by Simpson quadrature. The first transfer and return occur at 0.7853981634 and 1.5707963268 in model time.
4. Compare against [the six-line register](UNIFICATION.md). Two trigrams label each hexagram. Corresponding lines yield three digits with binary weights 4, 2 and 1. The 24 distinct-digit words each have one reflected Yang Hui parity hit and multinomial coefficient 105. The recovered signs agree at every address up to one overall sign. Flipping that sign leaves the ray unchanged.

As a control, [action_test.js](action_test.js) evaluates the solver in a separate JavaScript context that denies access to Math.PI, the direct and inverse trigonometric functions, and the entire Pascal lookup table. It recovers exactly the same launch vector and length **3.1415926535897887**. A reference value is used only to check the result. The optional geometric phase display calculation and the independent analytical proofs use ordinary angle conventions.

## Which action is native?

The repository's [unified closure study](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/unified-closure-action/unification/UNIFIED_CLOSURE_ACTION.md) varies constitutive response and static potentials. Its interface minimization glues shared traces. Those variables do not determine a time path through the 64 addresses. The companion [octal sweep](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/unified-closure-action/pi_sweep_extension/PI_SWEEP_GRAVITY_BRIDGE.md) treats addressing separately.

Here “native action” means the canonical real action giving the [resolved engine equation](MODEL.md), $i\dot z=\partial E/\partial\bar z$. Its integrand is $-\operatorname{Im}(z^\dagger\dot z)-E(z)$. In linear evolution the first term equals the energy point by point. The [fixed-endpoint variation](STATIONARY.md) explains the saddle. The [energy proof](GROUND.md) uses a spectral bound and convex contact cost to cover every complex preparation at power up to 6 and contact strength 0 through 2.

The [I Ching work metric](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/WORK_METRIC_FROM_THE_CONSERVED_NORM.md) motivates the Euclidean norm under diagonal independent records and a norm-preserving Walsh read. Removing phase, measuring length and choosing a chamber detector are additional decisions. [Study 20](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/pascal-selection/README.md) identified a signed volume and a limitation of a 36-coordinate read. The present search retains the child amplitudes and derives the sign from equality in a transport bound. It makes no assumption that an isolated conservative system relaxes to that state.

## Where the result changes

- **Nonlinear contact.** At strength 1 and power 6 the same launch gives length 3.143839456, action 3.191654690 and geometric phase 3.318734360 radians. A shortest geodesic between opposite chambers cannot be attained for positive contact at regular nonzero power. The nonlinear infimum remains open.
- **Intercell coupling.** A [resolved neighbour](EXCHANGE_PORTS.md) prevents the exact length-π local exchange for any positive coupling on all four ports. Uniform coupling leaves the signed pattern invisible to that interface. These are equality tests, without a claim about the next-best path.
- **I Ching routes.** The [six dual paths](ROUTE_ACTION.md) tie on native linear energy and action for the specified launches. With 4, 2, 1 used as amplitudes, maximizing the fourth-order coefficient of return fidelity selects 1456 and equal in-phase chambers. Equal route weights restore the tie. The interactive table shows the score divided by 21 compared with the integer table in that chapter.
- **Digits and timing.** The [earlier clock experiment](NATIVE.md) extracts digits from a measured angle using an observer's numerical rule. The variational results here do not supply BBP deposits, an octal decoder or an autonomous sequence of vertex visits.

The open physical question is whether a specified source and detector make strong chamber contrast worth its cost. One falsifiable test would couple an independent receiving cell, measure the signal in that receiver, and compare the preparations at fixed source power across ports. If the optimum moves with the readout, the claimed selection belongs to that apparatus.

## Reproduce

Run from the source directory with Node, Python, NumPy, SciPy and SymPy. Browser tests additionally use Playwright and Chromium.

    python -B bundle.py
    node action_test.js
    node experiments.js action 0 --csv
    python -B stationary.py
    python -B ground.py
    python -B transfer_opt.py
    python -B action_audit.py
    python -B route_action.py
    python -B exchange_ports.py
    python -B action_browser_test.py
    python -B research_browser_test.py

The archive includes four action experiment CSVs, the proof checks and the offline applications. The following six chapters give the assumptions and independent calculations.
