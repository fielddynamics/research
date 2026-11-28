# Maxwell's equations on the cube

*The eight corners of the cube are the eight components of Maxwell's equation · Gravity Field Dynamics (GFD) · Field Dynamics Research · November 2026*

**Status:** [T] for the algebra, with a script that checks every step ([`verify_maxwell_on_the_cube.py`](verify_maxwell_on_the_cube.py), 22 checks, [output](verify_output.txt)). Where the note reads the algebra physically, it says so.

Step 2 of the electromagnetic work. Step 1, [Maxwell's equations from the SST action](../maxwell-from-the-sst-action/), derived the field equations from the action and showed that the action sets the coupling's strength. This note asks what the cube sets.

---

## Why this matters

GFD's geometry is exact: a cube holding a stellated octahedron, whose two tetrahedra are the two roots of the tetrad equation. The [coupling algebra](../../coupling-algebra/) already shows that the cube's eight corners carry the eight basis elements of $\mathrm{Cl}(3,0)$, the geometric algebra of three-dimensional space. In that algebra Maxwell's four equations are a single equation. So the question is direct: **what does the cube say about Maxwell's equations?**

The answer has three parts, each exact:

1. **The four equations are the cube's four grades.** Its eight corners, split 1 + 3 + 3 + 1 by the Walsh grades, carry the eight components of Maxwell's equation: Gauss, Ampère–Maxwell, Faraday and the absence of magnetic charge.
2. **The derivative runs along the cube's edges.** Every edge joins a TetA corner to a TetB corner.
3. **Electric–magnetic duality is the exchange of the two tetrahedra's corners.** The map that sends each corner to its opposite corner exchanges TetA and TetB; on the cube's positions it is the spatial parity of the [tetrad-scheme proof](../../../proofs/tetrad-scheme-two-bounded-regions/). On the blades the corners carry, it is the Hodge dual, and applied to the field it is exactly the duality $\mathbf E\leftrightarrow\mathbf B$.

The action fixes how strongly light couples. The cube fixes the form of the equations: where the fields and sources sit, how the derivative connects them and which symmetry relates them. Together they give the whole of Maxwell's theory from GFD's own structures.

## The corners as the algebra [T]

Label each corner $s\in\{+1,-1\}^3$ by the blade $e_S$ with $S=\{i : s_i=-1\}$, so $(+,+,+)$ is the scalar $1$ (checks 1a–1e). A blade's grade is its corner's distance from the scalar corner, and the grades split the corners $1+3+3+1$.

![The cube's corners as the basis of Cl(3,0), with the two tetrahedra](diagrams/cube-corners-as-clifford-algebra.svg)

TetA is the parity class $xyz=+1$, the tetrahedron of the proofs. With $(+,+,+)$ as $1$ its corners carry the even elements $\{1,e_{12},e_{13},e_{23}\}$, and TetB's carry the odd elements $\{e_1,e_2,e_3,I\}$ (check 2a). With $(-,-,-)$ as $1$ the labels swap (check 2b), as the coupling algebra notes. Everything below that matters is the same under either choice.

## The four grades are Maxwell's four equations [T]

Write the field and the source as multivectors,

$$F=\mathbf E+I\mathbf B,\qquad J=\rho-\mathbf J,\qquad I=e_1e_2e_3,$$

and Maxwell's equations become one equation (units with $c=1$):

$$\boxed{\;(\partial_t+\nabla)\,F=J\;}$$

Its four grades are the four equations (checks 3b–3e):

![The four grades of Cl(3,0) give Maxwell's four equations](diagrams/grades-are-maxwells-equations.svg)

| Grade | Corners | Equation | Source |
|---|---|---|---|
| 0 | $1$ | $\nabla\cdot\mathbf E=\rho$ (Gauss) | charge $\rho$ |
| 1 | $e_1,e_2,e_3$ | $\nabla\times\mathbf B-\partial_t\mathbf E=\mathbf J$ (Ampère–Maxwell) | current $\mathbf J$ |
| 2 | $e_{12},e_{13},e_{23}$ | $\nabla\times\mathbf E+\partial_t\mathbf B=0$ (Faraday) | none |
| 3 | $I$ | $\nabla\cdot\mathbf B=0$ (no magnetic charge) | none |

Every corner carries one component, with nothing left over. The field itself occupies six corners, three on each tetrahedron: $\mathbf E$ on the vector corners and $\mathbf B$ on the bivector corners (check 3a).

**What this placement means.** $\mathbf E$ and $\mathbf B$ are both observed fields, in the 3+1 spacetime that is TetA. The corners place them in the algebra of space, which the cube carries; they do not put $\mathbf E$ in the TetB subspace. What the placement shows is structural: the electric and magnetic parts of one field occupy the two tetrahedra's corners, never the same one.

## The derivative runs along the edges [T]

The derivative is $\nabla=\sum_i e_i\,\partial_i$. Multiplying a blade by $e_i$ moves it to the corner one cube edge away (check 4b), and every cube edge joins a TetA corner to a TetB corner (check 4a). So $\nabla$ always links the two corner sets. In Faraday's and Ampère's laws a change in $\mathbf E$ drives $\mathbf B$ and a change in $\mathbf B$ drives $\mathbf E$; on the cube each step of that exchange is an edge between the two tetrahedra.

## Duality is the exchange of the tetrahedra's corners [T]

![The vector derivative steps along cube edges; the antipodal map is parity and EM duality](diagrams/derivative-and-duality.svg)

The map $s\to-s$ sends each corner to its opposite. Because three is odd it exchanges TetA and TetB (check 5a): it is the spatial parity that carries one root of the tetrad equation to the other. On the blades it is multiplication by $I$, the Hodge dual, taking grade $k$ to $3-k$ (check 5b).

On the field, multiplication by $I$ is Maxwell's electric–magnetic duality (check 5c):

$$F\to IF:\qquad \mathbf E\to\mathbf B,\quad \mathbf B\to-\mathbf E.$$

The source-free equations are unchanged by it (check 5d). The sources are not: duality sends the electric charge and current on grades 0 and 1 to a magnetic charge and current on grades 3 and 2 (check 5e). So on the cube's corners, the duality of the free field and the exchange of the two tetrahedra are one operation, and $\nabla\cdot\mathbf B=0$, the absence of a magnetic source, is where that symmetry is broken by matter.

One distinction matters. This is the antipodal map acting on the corners, which relabels each blade by its dual. Spatial parity acting on the fields themselves, a reflection of space, is a different operation: it reverses $\mathbf E$ and leaves $\mathbf B$ unchanged. The statement here is about the corners.

## The invariants and light [T]

The field's two Lorentz invariants sit on the scalar corner and its opposite (check 6a):

$$F^2=(E^2-B^2)+2I\,(\mathbf E\cdot\mathbf B).$$

A light wave makes both vanish. A plane wave along $z$ with $\mathbf E$ along $x$ and $\mathbf B$ along $y$ solves the source-free equation and is null, $F^2=0$ (checks 7a–7b). Light is the field whose square has nothing on the scalar corner and nothing on the pseudoscalar corner: the opposite pair that the antipodal map exchanges.

## A note on vortices

In geometric algebra the magnetic field is a bivector: an oriented plane of rotation, which is what a vortex is. $\mathbf B$ sits on the three bivector corners, the rotation generators of the coupling algebra. This matches Maxwell's own picture, in which magnetic field lines were the axes of spinning vortices, and GFD's, in which molecular vortices are what atoms and molecules are.

## What is established, and what is a reading

| Statement | Status |
|---|---|
| The corners carry $\mathrm{Cl}(3,0)$; grades split $1+3+3+1$ | [T] |
| The four grades of $(\partial_t+\nabla)F=J$ are Maxwell's four equations | [T] |
| $\mathbf E$ and $\mathbf B$ occupy opposite tetrahedra's corners | [T], for either convention |
| $\nabla$ runs along cube edges, each joining TetA to TetB | [T] |
| On the corners, the antipodal map exchanges TetA and TetB and acts on the field as EM duality | [T] |
| That the cube's algebra is the physical seat of the electromagnetic field | a reading, not derived |

## What comes next

1. **Charge.** The scalar corner is where charge sources the field, $\nabla\cdot\mathbf E=\rho$. Closure already gives the electron's scale $r_e$. Ask whether the chamber-odd read $q=n_B-n_A$ ([matter, vortex and charge](../../hadamard-null-cone-vortex-flywheel/MATTER_VORTEX_CHARGE.md)) can be that source, with a continuity equation and a force law.
2. **Join the two steps.** Put the action's factor $e^{-2\Phi/c^2}$ into the cube form, $(\partial_t+\nabla)F=J$ with $\mathbf E\to\varepsilon\mathbf E$ and $\mathbf B\to\varepsilon\mathbf B$ in the sourced grades, and see how it acts corner by corner.
3. **Spacetime.** Lift the note from $\mathrm{Cl}(3,0)$ to the spacetime algebra $\mathrm{Cl}(1,3)$, where the tetrad's time leg enters, and relate it to the tetrad's 4 + 4 structure.

## Reproduce

```bash
pip install numpy sympy
python verify_maxwell_on_the_cube.py
```

The diagrams are drawn from the same corner labels the script checks.
