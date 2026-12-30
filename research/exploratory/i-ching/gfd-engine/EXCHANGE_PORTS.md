# A resolved neighbour spoils the shortest exchange

Connect two refined cells by any one of the four ports. Set ω = g = 0. Use the [same ray length and round trip](TRANSFER_OPT.md) as for the isolated cell. The lower bound π for a return via an orthogonal ray survives. Whether a native solution attains it depends on the interface.

| Required transfer | Resolved interface | Uniform interface |
|---|---|---|
| B₀ to A₀ with the neighbour empty at both ends, κ > 0 | Impossible at length π | Local χ attains π |
| Both B chambers to both A chambers, κ = 1 | Impossible at length π | Any nonzero combination of the two B copies of χ attains π |
| Entire cell 1 to cell 0, κ > 0 | Impossible at length π | Impossible at length π |

Here “both” allows arbitrary complex profiles in the direct sum, including launches on just one site. These exclusions concern equality. They give no positive gap and do not exclude longer paths.

## Local transfer

On an equality arc the entire state stays in the span of its endpoints. For a transfer confined to cell 0 the projected equations therefore coincide with those of the isolated cell. The unique candidate has signed Pascal profile χ on B₀ and then A₀. The intercell map kills the B₀ profile. On the A₀ profile it sends amplitude into B₁ with squared norm ratio κ²/9 for the resolved bond, zero for the uniform bond. The ratio at unit coupling follows from the integer area matrix as 3456/(36² × 24). The resolved neighbour cannot remain empty. In fact the neighbour power fraction from the B₀ launch begins as κ²t⁴/9 + O(t⁶), since the first hop has amplitude rate 2, the second has rate κ/3, and the initial field is real up to phase.

## Collective transfer

Order the full 264 coordinates by chamber across cells, then the eight origins. Use the diagonal chamber blocks A and B, cross block V from B to A and origin rows [P Q]. The base triangle switches sides in the port identification, so the same-chamber couplings also enter A and B. Geodesic equality requires

    Bb = E b,   VᵀV b = σ² b,    σ > 0,
    X b = 0,    X = stack(Q, PV, AV − VB).

Stack X, XB, XB² and XB³. The resulting matrix has 128 columns. At κ = 1 the resolved rank is 127 on each port. The sole candidate b = (χ,0) has Vb = −2b but Vᵀb has a nonzero second component. Thus the singular-vector equation fails. The same argument holds outside a possible finite set of κ values because a rank-127 minor is polynomial in κ and nonzero at 1, and the candidate remains in the kernel for every κ. The uniform rank at 1 is 126. Both copies of χ satisfy all equations, since the bond annihilates each signed profile on either side.

## Whole-cell transfer

Now A denotes one entire isolated Hamiltonian and V the cross block from cell 1 to cell 0. The same argument requires b in the image of Vᵀ and (AV − VA)b = 0. For each port, (AV − VA)Vᵀ has the full rank of V, namely 13 resolved and 4 uniform. Hence the restriction of AV − VA to that image is injective. Rescaling V by any nonzero κ preserves the ranks.

Run `python -B exchange_ports.py`. The test reconstructs the bond from [integer overlap counts](interface_audit.py), checks every entry against the JavaScript engine at κ = 1 and checks the leading leakage numerically at t = 0.001. Rank lower bounds use nonzero minors modulo 1,000,003. Explicit null vectors and the exact ranks of the small port matrices give the matching upper bounds. No period or digit sequence enters the tests.
