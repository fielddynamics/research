# How much of a finite field must a linear encoder retain?

**Every instantaneous face current together with the parent amplitudes requires the entire field** for the three linear systems below. Asking only for infinite-time means saves two complex coordinates per isolated or uniformly coupled cell. The resolved pair uses all 264 even for the means.

| Geometry | Full field | All parent histories | Parents and mean currents | Parents and instantaneous currents |
|---|---:|---:|---:|---:|
| Isolated cell | 132 | 125 | 130 | 132 |
| Uniform pair | 264 | 250 | 260 | 264 |
| Resolved pair | 264 | 258 | 264 | 264 |

Each number is an **exact minimum number of complex coordinates** when the initial field is arbitrary and the encoder is complex linear. Decoders may depend on time and may compute quadratic observables. No trajectory-specific data can bypass the encoder. The bounds are attained by projecting onto invariant subspaces and evolving there.

These results use the finite [refined cell](MODEL.md), one open port-0 bond for a pair, κ = 1 and g = ω = 0. The current family comprises all eight [oriented loops](CIRCULATION.md) per cell. The Hamiltonian is time independent and real symmetric. Results for other couplings, nonlinear motion, restricted measurement times or nonlinear encoders need separate arguments.

## The test for a dispensable direction

Write U(t) = exp(−itH) and P = E† for the [parent read](MEMORY.md). The current of z = x + iy is

    Jₗ(z) = xᵀ Rₗ y = z† Aₗ z,     Aₗ = Rₗ/(2i),

where Rₗ is real antisymmetric with entry −2Hᵢⱼ on each directed edge i → j. Suppose a linear encoder discards a vector d. The encoded inputs z and z+d are then equal for every z. Preserving the parent signal requires P U(t)d = 0. Preserving a current at time t requires

    Jₗ(U(t)d) + 2 Re[(U(t)z)† Aₗ U(t)d] = 0   for every z.

Setting z = 0 kills the first term. Since U(t)z can be any vector, the second term vanishes for all z exactly when Rₗ U(t)d = 0. This is why even a discarded state carrying zero current itself can matter in a superposition.

Let C contain P alone, or P with all rows of all Rₗ appended. Expanding the exponential shows that the largest possible discarded subspace is

    D(C) = ⋂ⱼ≥₀ ker(C Hʲ).

The kernel condition is also sufficient, since adding any element of D(C) leaves every requested output unchanged. D(C) is H-invariant and H is Hermitian, so D(C)⊥ is invariant as well. Projection onto that complement attains the lower bound n − dim D(C) with a closed linear evolution. Minimality here concerns linear encodings. Individual trajectories need not determine their initial fields uniquely.

## Exact rank growth

The entries run from j = 0 upward. Each number is the rank of the vertical stack C, CH, …, CHʲ. An unchanged rank implies invariance of the current common kernel under H and therefore no further growth.

| Geometry | P only | P with all Rₗ |
|---|---|---|
| Isolated cell | 36, 68, 98, 114, 122, 125, 125 | 116, 131, 132 |
| Uniform pair | 72, 136, 196, 228, 244, 250, 250 | 232, 262, 264 |
| Resolved pair | 72, 136, 198, 232, 252, 256, 258, 258 | 232, 264 |

For the resolved pair, the zeroth and first powers already certify the full transient requirement. These ranks concern the linear operators obtained by polarization. They do not count independently measured scalars or imply reconstruction from a few current samples.

## What averaging removes

Let Πₑ be the orthogonal projector for energy e. Integrating each phase exp(i(e−f)t) and dividing by the observation duration gives the infinite-time mean

    mean Jₗ(z) = z† (Σₑ Πₑ Aₗ Πₑ) z.

The same polarization test applies. Only directions already in D(P) are candidates for removal. Exact integer calculations show that D(P) equals the direct sum of the **entire** eigenspaces at energies 1 and 5 for each model here. This includes a zero-dimensional energy-1 space for the resolved pair. The check of the full energy multiplicities matters because a further visible partner at the same energy could contribute a mixed term.

Let Vₑ be any real basis matrix for a full eigenspace in D(P). The rank of the stack of Vₑᵀ Rₗ Vₑ over all loops is the extra dimension required at that energy. Orthogonalization is unnecessary for this rank test.

| Geometry | dim V₁ | dim V₅ | Extra at 1 | Extra at 5 | Remaining invisible directions |
|---|---:|---:|---:|---:|---:|
| Isolated cell | 1 | 6 | 0 | 5 | 2 |
| Uniform pair | 2 | 12 | 0 | 10 | 4 |
| Resolved pair | 0 | 6 | 0 | 6 | 0 |

In the first two rows, a basis of the remaining kernel is the [signed Pascal pattern](CIRCULATION.md) (χ,χ,0) at energy 1 and (χ,−χ,0) at energy 5, independently on each site. The uniform interface annihilates both patterns. The resolved bond changes the hidden eigenspace and removes the common null direction of its energy-5 loop forms. In all cases the discarded space for the mean measurements is a sum of subspaces within individual eigenspaces and its orthogonal complement gives a closed realization.

## Restricted launches

Suppose the initial field belongs to the specific family z₀ = E p₀ + D a, where the columns of D span D(P). The two parts are orthogonal and p₀ is read immediately. Any discarded direction must be D b. Even at t = 0, varying the parent quadratures in the polarization test forces P Rₗ D b = 0 for every loop. The exact stack has full column rank in all three geometries.

| Geometry | Parent launch | Rank of stacked P Rₗ D | Minimum launch with means | Minimum launch with transients |
|---|---:|---:|---:|---:|
| Isolated cell | 36 | 7 | 41 | 43 |
| Uniform pair | 72 | 14 | 82 | 86 |
| Resolved pair | 72 | 6 | 78 | 78 |

The transient minimum is attained by storing p₀ and a. For means the equal-energy argument still applies because the launch includes all of D(P), so the same mean-invisible signed directions may be removed. These counts measure input storage for the [restricted launch solver](effective.js). A propagator with time-dependent coefficients can reconstruct the required response. The launch family need not stay invariant as the system evolves.

## Reproduce the certificate

Run `python -B ranks.py` with Node, NumPy, SciPy and SymPy. The script reconstructs 36H from the [GFD64 model](reference/gfd64/model.py) and integer [section counts](INTERFACE_AUDIT.md), checks the engine's sparse matrix and all directed loop edges, and uses 2P and 36Rₗ as integral reads. These nonzero rescalings preserve kernels. Because loop supports are disjoint, the nonzero rows of their sum give exactly the same row collection as stacking them.

For a stage with previous kernel basis B, the next kernel is B times a basis for ker(C Hʲ B). The code computes integer columns spanning this latter kernel over the rationals. At each step it checks exact annihilation and independently checks column independence by elimination modulo the prime 1,000,003. A nonvanishing minor modulo the prime gives a lower bound on rational rank. Matching that bound to the kernel dimension certifies both sides of rank-nullity. Integer powers and nullspace products use arbitrary precision. Modular products stay below the square of the prime.

The same checks certify the restricted energy spaces and mean-current forms. Modular lower bounds on the full shifted matrices exclude additional eigenvectors at the energies in question. No energy-gap or singular-value tolerance enters these counts. The [independent numerical audit](REDUCTION_AUDIT.md) tests the implemented dynamics and the other port orientations.
