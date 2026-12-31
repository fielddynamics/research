# Can a long run of swirl and waist flow mimic a drain?

Yes. The prepared linear control in beat.py keeps six cap currents and summed waist current positive in all 3,201 samples from 0 through 160. Waist current ranges from 0.00106 to 0.00801. The net A-to-core and core-to-B currents both stay below 7 × 10⁻¹⁷ in magnitude. Over its 349.56-unit beat period the mean waist current vanishes. The two-frequency initial condition deliberately includes a relative phase.

## Exact linear obstruction

For the two caps define e = (q₊ + q₋)/√2 and o = (q₊ − q₋)/√2. The six cross-cap links have hopping −1/2. The total negative-to-positive current is

    J = Im[e† (11ᵀ − I) o] = 2 Im(e₀* o₀) − Im(e⊥† o⊥).

Subscript 0 means normalized projection onto (1,1,1), and ⊥ means the zero-sum complement. The two rotating R characters within ⊥ contribute separately. Even and odd amplitudes must overlap in a common character with a phase difference. A scalar term alone can coexist with unrelated rotating currents.

For the isolated linear 134-coordinate corner model lift the six entries q to (Uᵀq,Qq), with orthonormal columns U of Study 31 and Q = I − UUᵀ. The redundant entries satisfy Q(Qq) = Qq. The resulting real matrix L has rational entries and preserves this subspace. For each axial output row w, waist.py constructs the first exact rational dependence among w, wL, wL² and subsequent rows. The polynomial annihilates that output. The least common multiples for even scalar, even contrast and odd axial signals have degrees 6, 6 and 11 respectively. All are square-free and real-rooted. The product of the even polynomials and the odd polynomial have gcd 1.

Therefore every frequency difference contributing to J is nonzero. The infinite-time signed mean of J is exactly zero for every initial condition of the isolated linear corner cell. The smallest frequency gaps give possible beat periods 856.47 for the scalar channel and 349.56 for the rotating channel. These numbers do not establish a convergence deadline. Contacts, lattice coupling or external forcing change the hypotheses.

## Audit criteria

For inlet I, outlet O and direct A-to-B current D, an isolated cell satisfies dP_A/dt = −I−D and dP_B/dt = O+D. A persistent average through-current in a bounded cell requires compensating bypass flow. A finite closed lattice cannot maintain net inflow into a cell forever since the integral of net inflow is bounded by total power. For nonlinear runs compare signed window averages against absolute averages and inspect all three cuts, cap swirl, bypass and storage. Test phase coherence of matched even and odd rotating outputs.

## Reproduction

From the Study 36 engine folder, set PYTHONPATH to that folder. Run python -B with each of waist.py and beat.py as an absolute path. NumPy, SciPy and SymPy are required. output.txt and beat.txt contain results.
