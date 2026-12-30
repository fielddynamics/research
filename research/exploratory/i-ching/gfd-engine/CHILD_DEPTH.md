# The next two recursive meshes

The deeper Hamiltonian is already specified in [Study 19, refine.py](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/native-transfer/refine.py). Its depth d counts subdivisions beyond the 32 primary triangles. Put n = 2ᵈ. The two chambers together have 32n² tiles plus the same four origin coordinates. A shared edge inside an original primary triangle contributes a unit graph Laplacian. Across primary triangles the hopping is −n. The primary origin coupling is divided by n. These are the study's dimensionless assumptions. In particular the distinction between inner and outer edges always refers to the **original primary**, even after several subdivisions.

## Energy test

For a folded trigram cube at the previous scale, the radial branch needs energy 2 and the other three branches energy 6, with 5 as the previous signed reference. The alternate pair (1,5) can also be tested. The table gives exact multiplicities at unit inner strength.

| d | coordinates | 1 | 2 | 5 | 6 |
|---|---:|---:|---:|---:|---:|
| 1 | 132 | 1 | 6 | 6 | 1 |
| 2 | 516 | 0 | 0 | 0 | 9 |
| 3 | 2052 | 0 | 0 | 0 | 0 |

The original missing directions have a meaningful counterpart at depth 2. Their companion energies disappear. Neither fixed spectral pair survives there or at depth 3. These finite results leave other shifts, time rescalings and larger depths open.

## Nine exact states invisible even to the 132-coordinate cell

At depth 2 the six inner-degree-two subtiles within each primary triangle fall into three pairs. In each of its three corner children assign opposite amplitudes to those two subtiles and zero elsewhere. This gives 96 free coefficients across both chambers. The amplitudes cancel at each child center. Each active subtile has two zero neighbors inside its primary triangle, giving diagonal energy 2. Across its external edge impose zero total amplitude on all incident triangles. Then the sum of other incident amplitudes is the negative of its own amplitude. The hopping −4 supplies the remaining energy 4. All origin terms vanish by cancellation.

Solving these constraints leaves nine independent patterns. Every depth-1 quartet sum vanishes. Consequently every uniformly lifted hexagram pattern, including either signed Pascal pattern, is orthogonal to the entire energy-6 eigenspace. No evolution time changes that orthogonality in this static linear cell.

The dimension alone understates the connection. Permute the four tetrahedral labels and split by chamber exchange. The traces of these actions are

| Sector | identity | (01) | (01)(23) | (012) | (0123) |
|---|---:|---:|---:|---:|---:|
| Even | 4 | −2 | 0 | 1 | 0 |
| Odd | 5 | −3 | 1 | 2 | −1 |

The even sector is precisely the representation of the four signed face columns X in [the Walsh derivation](UNIFICATION.md). Its character counts fixed labels multiplied by permutation sign. The odd sector adds one further copy of the sign representation. Each sector therefore includes a triple transforming as the signed standard representation. Marking a face leaves a permutation group on three labels. Each triple then contains a two-dimensional contrast space among those labels, as in the missing transverse modes of the folded cube. This identifies their symmetry type. It gives neither the required eigenvalue splitting nor a dynamical coupling to a uniformly lifted parent state.

## Certificate

Run `python -B child_depth.py` with NumPy, SciPy and SymPy. It reconstructs the integer matrix nH, checks 48n(n−1) inner and 96n outer bonds, and matches depth 1 to the GFD reference. Elimination modulo 1009 gives upper bounds on real nullities. At depth 1 the reference eigenmodes give the matching lower bounds, checkable by rational nullspaces of 2H. At depth 2 the rational construction gives nine independent columns and the modular upper bound excludes additional modes. The character calculation acts on actual mesh vertices and checks every representative on the rational basis. All the other zero entries follow from full modular rank.
