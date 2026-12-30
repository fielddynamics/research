# Half the cube is outside the chambers. Which tiles does the core read?

**The two tetrahedra together occupy exactly half the cube. Every ray parallel to a cube axis through the square face still intersects both tetrahedra.** This distinguishes the volume occupied by the solids from what a projected read sees. A third question concerns the first time-dependent signal at the core.

## Counting physical space once

Use the cube $[-1,1]^3$ and the tetrahedral sign vectors in [the model](MODEL.md). Each face has 16 equal triangular children. Coning one child to the Origin gives volume $1/24$ by its coordinate determinant. One tetrahedron contributes $64/24=8/3$. Each of the eight faces of the common octahedron consists of four medial children, so the overlap has volume $32/24=4/3$. The same result follows by splitting $|x|+|y|+|z|\le1$ into eight simplices.

| Region | Volume | Cube fraction |
| --- | ---: | ---: |
| Shared core | 4/3 | 1/6 |
| Only A | 4/3 | 1/6 |
| Only B | 4/3 | 1/6 |
| Outside both | 4 | 1/2 |

The chamber sum $16/3$ counts the overlap twice. The union has volume 4. Outside both means geometric void in this count. The engine evolves amplitudes on a graph. It assigns no density or vacuum equation to this exterior. A central Triforce triangle remains a real address with a dynamical amplitude. The historical [corner-before-centre completion rule](https://github.com/fielddynamics/research/blob/main/docs/06-engine-synthesis/02-recursive-triforce-3-plus-1-and-64-address-closure.md) tracks binary visits, a different measurement.

## Projection and Paper IV

Fix $y,z$ in the square. In TetA the allowed $x$ range is $[-1+|y+z|,1-|y-z|]$. Its length is $2(1-\max(|y|,|z|))$. TetB has the reflected interval. Both project to the whole square, even where neither fills most of a ray. The unit sphere through the core vertices projects to a disc of area $\pi$. The square-to-disc area ratio is $4/\pi$. Taking its square root supplies one geometric interpretation of [Paper IV's port factor](PAPER31.md).

The octahedron itself projects to the diamond $|y|+|z|\le1$, area 2. Comparing cube and unit ball volumes gives $6/\pi$ instead. Equal port weights also reproduce the isotropic quadratic moment exactly because $T^TT=4I$ and unit normals are $\pm T_i/\sqrt3$. The [four-port research](https://github.com/fielddynamics/research/blob/main/research/four-port-field-model/README.md) explains why selecting a particular projection is a physical assumption. No exterior volume or circular screen enters the solver.

## How an individual tile first reaches the core

Start an isolated resolved cell on a single tile $(f,c,u)$ at admissible amplitude $a$, with zero depth penalty. The first nonzero core amplitude is order $t^d$. Its squared norm is $|a|^2 C t^{2d}+o(t^{2d})$. The table gives $C$ for the four Origin components, also valid for the lifted and octahedral models. The last column is the **additional** coefficient in the corner variant, from the orthogonal pair of core modes. The total there is the sum of both columns.

| Tile condition | Example | Per chamber | $d$ | $C$ | Extra |
| --- | --- | ---: | ---: | ---: | ---: |
| $f=c=u$ | A000 | 4 | 1 | 1 | 0 |
| $f=c\ne u$ | A001 | 12 | 1 | 1 | 1/3 |
| All distinct | A012 | 24 | 2 | 3 | 4/3 |
| $f=u\ne c$ | A010 | 12 | 3 | 4/3 | 4/27 |
| $c=u\ne f$ | A011 | 12 | 4 | 1/12 | 1/108 |

Let $B$ be the tile block and $W$ the four-row tile-to-Origin map. The shortest paths of length $d$ give $C=\|WB^{d-1}e_j\|^2/(d!)^2$ for tile index $j$. This follows by integrating once per hop. Bounded diagonal contact shifts near a regular launch add no new hop and cannot affect the leading term. Core internal edges likewise require a further step. The six-axis map $U$ preserves the norm. For the corner variant let $D$ mark the axis touched by each medial child, zero if none. Its extra coefficient is $\|(I-UU^T)DB^{d-1}e_j\|^2/(d!)^2$. The two read components are orthogonal. The check uses integer-scaled matrices and actual triangle coordinates. The orders are short-time response orders, with no discrete waiting time imposed.

**Exactly the 24 tiles at distance two form the maximal Chinese Pascal shell.** Pair corresponding I Ching lines into the digits $(c,u,f\oplus c\oplus u)$. These digits are distinct exactly when $f,c,u$ are distinct. Only then does one of the four reflected Yang Hui tests hit and the multinomial reach 105. See the [Pascal synthesis](https://github.com/fielddynamics/research/tree/main/research/exploratory/i-ching/pascal-synthesis). These 24 addresses per chamber differ from the 24 corner-sensitive medial tiles across both chambers.

Individual signals can cancel. The signed Pascal shell pair $(\chi,\pm\chi,0)$ is a linear eigenvector at rate 1 or 5. It has zero core amplitude and drives neither read. At equal occupied contact magnitudes the nonlinear shift is common too. Thus a stationary closed shape can coexist with a silent core. Neither coverage nor count alone predicts transmitted power.

Run `python -B void31.py` for exact cone, projection, address, propagation and cancellation checks.
