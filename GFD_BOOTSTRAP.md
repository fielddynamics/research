# Gravity Field Dynamics · a first reading

GFD starts with a tetrad, a local frame whose quadratic product gives the spacetime metric. Spatial parity exchanges two orientation classes. The framework calls the associated sectors TetA and TetB and assigns physical content to both. **The metric alone cannot decide that assignment.** A Field Object owns an inventory. In the proposed closure picture it reads its environment, settles a response and registers what an enclosing system can use.

## Which source answers which question?

Use [llms.txt](llms.txt) for names and core equations, then the [proof index](proofs/README.md), individual scope sections, Lean audits and manuscripts. [Coles Notes](GFD_COLES_NOTES.md) supply the synthesis. See [standing instructions](CLAUDE.md) for precedence, publication history and errata. Treat Papers I–VII as history.

[T] means a mathematical result with a script. [T+L] covers only the statements identified by the Lean audit. [D] depends on physical premises. [O] compares observations. [E] marks exploration. A grade belongs to a claim. Never transfer a package grade to every application.

## Reconstruct the model

1. **Geometry [T].** Write η = diag(−1,1,1,1) and g = eᵀηe. Under the magnitude reading (M), equal pair relation and noncollapse in three dimensions, four equal legs of length √3 have Gram 4I−J, with J all ones. The sign vectors (+++), (+−−), (−+−), (−−+) and their negatives fill the cube. Adjoining a row of ones gives H₄. Divide by 2 for an orthogonal transform.
2. **Counts [T].** K=4 legs. The graded trace f(K,s)=1+sK+K² gives 21, 17 and 13 at s=+1,0,−1. The continuous share difference σ=2μ−1 is distinct from s. Substitution f(4,σ)=13+8μ is a change of variables. It cannot select μ.
3. **Partition [T within class].** Here g denotes acceleration magnitude, x=g/a₀ and y=x². Reciprocal exchange with mass-action screening gives odds xᵏ. Taking strengths to be accelerations selects k=1. Then μ=x/(1+x), g=μg+μa₀. The second contribution is bounded by a₀. Use the empirical a₀=1.2×10⁻¹⁰ m s⁻² for the galactic comparison, fixed across galaxies.
4. **Field [D].** With the stated quasi-static action, div(μ∇Φ)=4πGρ. The net-field rule assigns the partition to a drained NET Field. Drainless systems use bare G. This assignment needs a drain criterion, a registration surface and a settlement principle. On galaxy rotation curves the scalar law gives the same curve as the Famaey–Binney simple MOND function. The radial acceleration relation alone cannot separate them.
5. **Recursive read [T].** Three four-way digits give 64 addresses. One simultaneous order-three action leaves 22 orbit averages. Removing the mean leaves 21 contrasts in grades 1,4,16. **Conditional step [D].** To obtain the tree value of G requires a source selecting 17/13 times the intensity determinant, a common intensity α and a continuum action. No finite count fixes these premises.

## Short routes

Follow the identifiers in [the handbook](GFD_ALGEBRA.md). These are reading routes. For prerequisite closure use [the DAG](proofs/dag_manifest.json).

| Question | Start here | Check before using |
|---|---|---|
| How does the frame close? | P03 → P01 → P02 → P06, with P04 for sign coordinates | (M), scale and orientation |
| Which modes and currents survive? | P04 → P17, P16 → P31, P05 and P10 for permutations and transport | Graph, weights and phase convention |
| Why this law? | P07 or P18, then P08. Compare P27 | Degree, work and independent-face counterexample |
| How does it act? | P13 → P14, P19 → P20 → P21 → P22 | Static limit, ownership and tide |
| Which bimetric result? | P09 and P15 | Legendre dual versus failed lock |
| Why 21? | P23 → P24 → P25 → P26, with P11 and P12 for other representations | Pointing, depth, trace and determinant |
| What can data rule out? | P28 → P32, P29 → P30 for angular proposals | Fixed model class and sample |

Use [derivations](GFD_DERIVATIONS.md) to reproduce the steps, [invariants](GFD_INVARIANTS.md) to test changes of representation and [frontier](GFD_FRONTIER.md) before extending a result. The [registry](GFD_THEOREMS.json) gives selected claim dependencies. The [audit](research/knowledge/README.md) describes how to reproduce the checks and find source passages.

### Closed-book check

Explain why the constant mode survives a completed block, construct two exchange-symmetric laws with different slopes, derive the sign of the Poisson source, and exhibit two normalised basis-invariant scalar responses with different gain powers. Then compare your answers with the derivations. A correct numerical value for G without its three assumptions fails this check.
