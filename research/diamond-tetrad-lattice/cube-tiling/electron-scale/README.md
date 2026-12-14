# The Electron Scale of the Cube: a Definition and Its Exact Consequences

*Field Dynamics Research, research folder, 2026-12-13. Status: research, not a proof. Verification: `python3 verify_electron_scale.py` (24 checks; lengths exact as squared fractions, physical values from CODATA 2018).*

`cube` `stellated-octahedron` `Field-Origin` `electron` `classical-electron-radius` `scale` `tiling` `research`

---

## What this note does

The one-cube proofs fix the shape of the cube and its stellated octahedron, but not its size. This note fixes the size by a **definition**: the classical electron radius is the distance from the Field Origin to a vertex. It then lists the exact lengths that follow.

An earlier draft tried to *select* this length as the unique one satisfying two conditions. That argument does not hold, and the note records why (see "What the definition does not do"). The definition is a premise. Its consequences are exact once it is adopted, and none of them selects it.

Convention: TetA is the tetrahedron with vertices $xyz = +1$ (the Gram-matrix and Hadamard convention), TetB its parity image $xyz = -1$.

## Definition (premise)

In the mathematical cube $\{\pm1\}^3$, the distance from the Field Origin to a vertex is $\sqrt3$. Identify that distance with the classical electron radius

$$r_e = \frac{e^2}{4\pi\varepsilon_0 m_ec^2} = 2.8179403262\times10^{-15}\ \text{m (CODATA 2018)}.$$

The physical scale factor is then

$$\lambda = \frac{r_e}{\sqrt3}.$$

## Exact consequences [T, given the definition]

| Length | In the mathematical cube | Physical | Value |
|---|---|---|---|
| Cube edge | $2$ | $2r_e/\sqrt3$ | 3.254 fm |
| Tetrahedron edge | $2\sqrt2$ | $2\sqrt2\,r_e/\sqrt3$ | 4.602 fm |
| Field Origin to vertex | $\sqrt3$ | $r_e$ | 2.818 fm |
| Field Origin (core octahedron) circumradius | $1$ | $r_e/\sqrt3$ | 1.627 fm |
| Field Origin face distance | $1/\sqrt3$ | $r_e/3$ | 0.939 fm |
| Shared octahedron circumradius | $1$ | $r_e/\sqrt3$ | 1.627 fm |
| Shared octahedron edge | $\sqrt2$ | $\sqrt2\,r_e/\sqrt3$ | 2.301 fm |

Notes on the table (checks in brackets):

- **The Field Origin's faces lie in the tetrahedra's face planes** (2a, 2b), at $1/\sqrt3$, one third of the vertex distance (2d). So under the definition the Field Origin's faces sit at exactly $r_e/3$ (5f). This is the same "one third of the way out" fact as [`docs/01-foundations/10-stellated-octahedron.md`](../../../../docs/01-foundations/10-stellated-octahedron.md).
- **The shared octahedron.** Where four cubes meet around an edge, their four wedges close into one octahedron ([pixel tiling and closure](../../../stellated%20octahedron%20geometry/pixel_tiling_and_closure.md)). For the edge $x = y = 1$ its vertices are:
  - the centres of the four faces that meet along that edge, $(0,1,0)$, $(2,1,0)$, $(1,0,0)$, $(1,2,0)$, each face shared by two cubes (3d, 3e);
  - the edge's two endpoints, $(1,1,\pm1)$, which are cube corners (3d).

  Its circumradius is 1 and its edge $\sqrt2$ (3a, 3b). An octahedron's edge is always $\sqrt2$ times its circumradius, so an edge of $2\sqrt2$ with circumradius 1 is impossible (3c). It is congruent to each cube's own Field Origin (3f).
- **Every linear size in the lattice is fixed once $r_e$ is given.** That is all the definition does.

## What the definition does not do

**It is not selected by the Compton wavelength or by $a_0$.** With $\lambda = r_e/L$, whichever cube length $L$ is chosen becomes exactly $r_e$ (4a). So:

- the condition "$\lambda_C$ is a whole number of the chosen length" reduces to $\lambda_C/r_e = 2\pi/\alpha = 861.02\ldots$ for every $L$. That is an identity of the definitions (`GFD_COLES_NOTES.md`, Paper VII, result 5), and it is not an integer (4b, 4c);
- $a_0 = K^2Gm_e/r_e^2 = 1.225\times10^{-10}$ m/s² contains no $L$ (4d).

Neither condition distinguishes the vertex distance $\sqrt3$ from the cube edge 2 or the tetrahedron edge $2\sqrt2$. The choice of $\sqrt3$ is the definition.

**The $r_e/3$ face distance is not evidence for the definition.** It is a precise consequence that can be explored against the open question of the throat ratio [E]. It is not a reason the definition must be true.

## Status of the surrounding claims

- **Local geometry [T+L], forced given premise (M).** A regular tetrahedron and its parity image fill the cube's corners as the stellated octahedron ([`proofs/forced-tetrahedral-frame/`](../../../../proofs/forced-tetrahedral-frame/), [`proofs/hadamard-cube-frame/`](../../../../proofs/hadamard-cube-frame/)). Both rest on the magnitude reading of $\eta$, $|\eta| = I$. That the eight corners are the frame's null directions is Proposition 1 of the null-cone manuscript ([`papers/null-cone-boolean-operator/`](../../../../papers/null-cone-boolean-operator/)), checked by script, not in Lean.
- **The cubic packing is research, not a proof.** The [cube-tiling note](../README.md) shows two distinct labellings:
  - uniform (U): every cube is identical, with the same root in every cube;
  - closure (C): the roots alternate in a checkerboard.

  The framework has not yet chosen between them. Any continuum statement that relies on one of them must say which.
- **The electron tile.** The two independent routes to $r_e$ are electromagnetic stability and $K\sqrt{Gm_e/a_0}$ (`GFD_COLES_NOTES.md` §7.3). Paper V's third route, the coupling test $a_0/(Gm_e/r_e^2) = 15.93$, rearranges the same relation $a_0 = K^2Gm_e/r_e^2$. The independent third route is the closure-topology route of [`docs/03-fundamental-constants/02-electron-mass.md`](../../../../docs/03-fundamental-constants/02-electron-mass.md), which gives $m_e$ without $m_e$ as an input [D]. Papers I–VII are historical: cite their results as restated in the Coles Notes.
- **The Compton clock [E].** The reading of the Compton frequency $m_ec^2/\hbar$ as the clock of one 64-subchannel closure cycle is exploratory ([`research/photonic/read_sweep_synthesis.md`](../../../photonic/read_sweep_synthesis.md)). It is not a result of Paper V.
- **The Hubble conversion [E].** $H = 2\pi a_0/(c\sqrt{K/\pi})$ gives 70.21 km/s/Mpc with $a_0 = K^2Gm_e/r_e^2$, and 69.92 with $a_0 = 1.220\times10^{-10}$ (`GFD_COLES_NOTES.md` §7.4).

## Open

- A reason for the definition: why $r_e$ should be the vertex distance rather than another length of the cube.
- The choice between labellings U and C.
- A discrete lattice action whose continuum limit recovers the SST action, and through it the field equation $\nabla\cdot[\mu\nabla\Phi] = 4\pi G\rho$, with $\mu$ following as $dF/dy$. Any such action inherits the single scale fixed here.

## Files

| File | What it does |
|---|---|
| [`verify_electron_scale.py`](verify_electron_scale.py) | 24 checks: the two tetrahedra (1a–1d), the Field Origin's faces and the one-third ratio (2a–2d), the shared octahedron (3a–3f), why the scale selects nothing (4a–4d), the physical lengths (5) |

## Related

- [The cube tiling](../README.md): the two labellings U and C, and the scale ladder.
- [Pixel tiling and closure](../../../stellated%20octahedron%20geometry/pixel_tiling_and_closure.md): the shared octahedra.
- [The electron mass](../../../../docs/03-fundamental-constants/02-electron-mass.md): the routes to the closure scale 2.82 fm.
