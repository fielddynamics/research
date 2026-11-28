# Plate 02 — Stellated circular envelope

[Atlas index](../README.md) · [Editable SVG](../figures/02-stellated-circular-envelope.svg)

![Idealized vector construction](../figures/02-stellated-circular-envelope.svg)

## Geometric reading
Two interlaced equilateral triangles, inner cube-like lines, six large circular lobes and paired smaller circular loops between them. The outer lobes and small rings are idealized to retain their evident organization; their radii have not been fitted.

## Algebraic intersection
Let the cube corners be $v\in\{\pm1\}^3$, chamber label $p=v_xv_yv_z$, and viewing axis $n=(1,1,1)/\sqrt3$. Orthographic projection $\Pi=I-nn^T$ maps the axial pair to the centre and the other six to a regular hexagon with radius $R=\sqrt{8/3}$. Each chamber contributes one of two opposite equilateral triangles plus a central projected vertex. With general radius $R$, each triangle has area $3\sqrt3 R^2/4$; their intersection is a hexagon of radius $R/\sqrt3$ rotated by $30^\circ$ and area $\sqrt3 R^2/2$. The intersection is $2/3$ of each triangle and $1/2$ of their union. These planar fractions must not be equated to GFD's constitutive $\mu$, to the 3D octahedral volume, or to the Flower port matrix.

The six peripheral directions are three antipodal pairs from the original four tetrahedral axes. For equal-radius disks with separation $d$, the overlap is
$$A_2(R,d)=2R^2\arccos(d/(2R))-\tfrac d2\sqrt{4R^2-d^2},\quad 0\le d\le2R.$$
At $d=R$ the normalized overlap is $2/3-\sqrt3/(2\pi)$ of one disk. These are useful candidates for an area-weighted boundary kernel; they are not the inherited $W$ unless the actual subtriangle integral is derived. As in the earlier four-port work, separate geometry, weighting and dynamics.

## New question
Construct a projected overlap matrix $C_{ij}=A_2(R,|x_i-x_j|)$ with a separate inner/outer radius ratio, diagonalize its sixfold modes, and compare the common and contrast eigenvalues against the inherited Flower overlap. Test whether the circular arcs arise from level sets of a calculated response rather than imposed envelopes. The central axial pair remains two original registers.

**Verification:** `test_02_star_overlap_and_lens`, `test_03_cube_projection_area_and_hidden_coordinate`.

See [source register](../SOURCES.md) for the inherited mathematical context.
