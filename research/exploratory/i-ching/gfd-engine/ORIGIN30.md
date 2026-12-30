# Which single triangles turn the Origin vector?

**Eight of the 32 directly coupled triangles keep the Origin vector on a fixed line. The other 24 generate elliptical polarization from a single real amplitude.** Both classes start with the same scalar and vector powers to leading order. Their first difference in polarization comes from two hops through the surface.

## Where the octahedron enters

In the resolved cell the [engine](engine.js) evolves 128 surface amplitudes and four at the common Origin. Write the latter as a scalar $o$ and a complex three-vector $v$. With tetrahedral signs $S_f$ in the order +++, +−−, −+−, −−+, the actual Origin equations are

$$
i\dot o=-\tfrac12\sum_{f,u}(A_{ffu}+B_{ffu}),\qquad
i\dot v=\tfrac12\sum_{f,u} S_f(A_{ffu}-B_{ffu}).
$$

There is no hopping within those four coordinates and no contact term on them. The four rows $W$ mapping the surface to the Origin obey $WW^T=8I_4$. Thus only four independent complex combinations drive the Origin instantaneously. The Origin drives the surface back through $W^T$. Other surface combinations can become visible later.

The two tetrahedral sign sets together give the eight face normals of an octahedron up to normalization. Every signed permutation of the three axes acts on the full field, fixing $o$ and transforming $v$ by that orthogonal matrix. An odd number of sign reversals exchanges A and B. Relabel $f,c,u$ by the induced tetrahedral permutation. The script checks all 48 transformations against every nonzero Hamiltonian entry and every contact pair. Since the nonlinear multiplier uses only the pair radius, the symmetry holds through evolution, including at unit contact strength.

The separate 15-coordinate `return` model has six explicit axial core vertices, twelve edges between them, eight corners and one Origin. The resolved cell has no six independent core amplitudes. Its symmetry and its vector response do not demonstrate a sequence of visits to those vertices or a clock.

## Equal first drive, different second derivative

Start from real amplitude $a=\sqrt6$ on one triangle, with every other coordinate zero. Use one isolated resolved cell with zero depth penalty. The 32 tiles with $f=c$ form two symmetry orbits. The eight with $u=f$ include A000. Axis permutations fix this launch, forcing $v_x=v_y=v_z$ through the entire regular trajectory. Thus the phase-independent polarization

$$
L=-i\bar v\times v=2\Re v\times\Im v
$$

vanishes. The 24 with $u\ne f$ include A001. Only the exchange of Y and Z survives among permutations of the axes for this representative.

Both representatives have the same Origin column $H_{O,j}=(-1,1,1,1)^T/2$. The columns $(H^2)_{O,j}$ are respectively zero and $(2,-2,0,0)^T$, by exact summation over the intermediate tiles. Neither launch occupies a contact, so the contact force is initially zero. The Origin therefore starts as

$$
(o,v)^T=-iat H_{O,j}-\tfrac12 at^2 (H^2)_{O,j}+o(t^2).
$$

For either input the scalar and vector powers divided by $t^2$ approach 1.5 and 4.5. For A001 the real X correction produces $L/t^3\to(0,6,-6)$. Orthogonal transformations preserve the magnitude of this axial vector, so the result covers its entire orbit. This measures the relative phase between Cartesian components. It implies neither a steady angular velocity nor a closed orbit.

## Measurements from Engine.step

The powers below are absolute, with total power six. Each row uses unit contact strength except the last.

| Tile | Time | Scalar power | Vector power | Polarization magnitude |
|---|---:|---:|---:|---:|
| A000 | 0.25 | 0.064654 | 0.222016 | 0 |
| A001 | 0.25 | 0.038002 | 0.149916 | 0.060030 |
| A000 | 1 | 0.149180 | 0.504019 | 0 |
| A001 | 1 | 0.001961 | 0.236467 | 0.062872 |
| A000 | 4 | 0.007027 | 0.031323 | 0 |
| A001 | 4 | 0.003789 | 0.049889 | 0.012717 |
| A001, linear | 1 | 0.012623 | 0.048219 | 0.041309 |

At $t=1/16384$ the measured A001 value of $L_y/t^3$ is 5.99999973. Turning off the contact interaction preserves the onset and changes the later trajectory. Sampling every 1/64 through time four gives power and energy drifts below $1.1\times10^{-12}$ and component symmetry errors below $3\times10^{-16}$. The largest sampled contact radius for A001 at unit contact strength is 0.906484 rounded upward.

Run `node origin30.js` for the checks and JSON, including both quadratures of each Origin amplitude.
