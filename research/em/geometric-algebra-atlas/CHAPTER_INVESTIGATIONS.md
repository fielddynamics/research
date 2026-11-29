# Algebraic investigation register

Nine separately scoped investigations, preserving the earlier atlas and its source register. These are mathematical extensions of the archived models, not newly established physical identifications.

- [01 — Recursive boundary memory](chapters/01-recursive-star-cluster.md)
- [02 — Circular overlap as a positive response kernel](chapters/02-stellated-circular-envelope.md)
- [03 — Recovering the hidden coordinate dynamically](chapters/03-hexagonal-block-wireframe.md)
- [04 — Arbitrary edge refinement and exact closure](chapters/04-trisected-cube-network.md)
- [05 — Coherent interference of native compact rings](chapters/05-sixfold-flower.md)
- [06 — Orthogonal four-child multiresolution read](chapters/06-trihexagonal-refinement.md)
- [07 — Edge Hodge projectors and settlement tangent](chapters/07-twelve-direction-junction.md)
- [08 — Phase-sensitive boundary records](chapters/08-sixfold-flower-repeat.md)
- [09 — Pair Gram versus collective overlap](chapters/09-cube-and-trefoil-ring.md)

Run `python -m pytest -q test_chapter_investigations.py`. The 20 cases cover ten test functions.

## Combined verification

Fresh execution of `verify_all.py`: atlas 50, collective 65, settlement 17; total 132 passing cases (including overlapping historical checks). No upstream Lean or physical calibration was performed. The new investigations use the preserved atlas source snapshot, not a fresh upstream repository audit. Existing SVGs are preserved; no new image measurements were performed.

## Second research pass — nine independent tasks

The new sections are integrated into the primary chapters. Each addresses a mathematical question particular to the geometry, rather than adding a generic identity.

| Task | New result | Verification focus |
|---|---|---|
| 01 | Nested polygon Jacobi reduction; native diamond/tree loop correction at moment 16, Origin correction at 18; exact rank-four filtered formula | Direct sparse moments, two prime modular witnesses, explicit path sum, common/contrast spectrum |
| 02 | Six-disk contrast onset and exact signed polar factorization of Flower overlap | Fourier spectrum, small-separation limit, conservative dilation |
| 03 | Complete finite-time observation spectrum and optimal multi-read schedule | Full matrix exponentials, 2/3/5 read Gram matrices |
| 04 | Exceptional internal modes at all chain poles, additional zero mode, static conductance decimation | Explicit eigenvectors, all graph eigenvalues, independent Schur calculation |
| 05 | Local cycle metric at all fourteen roots; phase energy and exact ten-cell compact state for candidate Kerr term | Full H36 residual including empty exterior, local load, nonlinear deformation counterexample |
| 06 | Proof 26's 21 invariant contrasts split into 14 even and 7 odd; reflection-resolved pointing spectra | Exact Burnside traces, projectors and character comparison |
| 07 | Discrete AQUAL tangent and fourth-order finite-spacing correction | Fourier and independent real-space Hessian, nonlinear finite difference, anisotropic Green function |
| 08 | Basis-independent circulation optimum of a native two-real-mode space | Hermitian current form, changed basis, direct bond evaluation |
| 09 | Exact complex quartic overlap energy; triple-region cancellation and common-driven threefold anisotropy | Independent geometric interval quadrature, real/complex contrast identities |

Implementation: [chapter_algebra_advanced.py](chapter_algebra_advanced.py). Tests: [test_chapter_algebra_advanced.py](test_chapter_algebra_advanced.py). Figures: `python plot_advanced_chapters.py`.

See [second-pass verification and limitations](ROUND2_VERIFICATION.md) for the source snapshot, reproducibility and model distinctions. Chapters 10 and 11 retain their existing mathematical content.
