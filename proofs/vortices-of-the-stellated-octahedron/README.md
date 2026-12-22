# Proof 16 · Phase Winding and Bond Currents on the Stellated Octahedron

*The 15-site cube graph and the 33-site Triforce graph · Gravity Field Dynamics · Field Dynamics Research*

`stellated-octahedron` `vortex` `ring-current` `standing-wave` `tetrahedral-symmetry` `Field-Origin` `Triforce` `proof`

---

[Read the proof](vortices_of_the_stellated_octahedron.pdf) · [LaTeX source](vortices_of_the_stellated_octahedron.tex) · [Internal review](referee_review.md)

**What a three-tile cycle shows.** Three outer tiles meet at each tip. In the Triforce graph, each tile carries one complex amplitude. A bond measures the exchange between two tiles. Following three exchanges in the same direction gives a ring current. The straight segments used to count crossings do not prescribe a particle path.

Theorem 2 treats a selected leg. The [eight-ring study](../../research/hadamard-null-cone-vortex-flywheel/SUSTAINED_TRIFORCE_FLYWHEEL.md) checks all 24 ring bonds together for a specified family of states. A nonzero average around a ring alone would leave the three individual directions undetermined.

**Where does a planar eye enter?** [Proof 49, Theorem II](../proof-49-hadamard-quadratures-and-face-vortices/proof.pdf) specifies how to interpolate between sites. [Proof 50](../proof-50-triforce-coupling-ratio/) tests currents through additional contact sites. The historical folder and filenames remain stable for earlier citations.

The original referee review led to five changes.
- it corrected the sign of the current;
- it added the octahedron's own edges to the cube graph;
- it stated the time-reversal degeneracy;
- it read the rotating wave in the coupled-oscillator sense;
- it gave hand proofs for the Triforce split.

The proof consolidates the research in [`research/diamond-tetrad-lattice/vortex-theorem/`](../../research/diamond-tetrad-lattice/vortex-theorem/THEOREM.md).

## The question

GFD always works with a cube holding a stellated octahedron. TetA and TetB interlock, and their overlap, the central octahedron, is the Field Origin, with centre O. Which stationary states carry current around an axis while vanishing at the sites on it?

## What a graph vortex means here

The proof works with the stationary states, the waves the cube can hold.
- **Stationary state:** an energy eigenstate. Its intensity pattern never changes.
- **Vortex:** a stationary state that winds around an axis and carries a current circulating around it.
- **How the current is measured:** sum the signed currents on bonds crossing a generic half-plane bounded by the axis. The proof shows every such half-plane gives the same value, so nothing depends on how it is measured.

The proof covers every Hamiltonian with the tetrahedral symmetry on two graphs:
- **the cube graph, on the cube's points:** the Field Origin (its centre O and its octahedron's six vertices, with the octahedron's edges) and the eight corners;
- **the Triforce graph, on the tetrahedral faces:** the centre O, the 8 central tiles and the 24 outer tiles, which are the Triforce's central and outer sub-channels.

The symmetry keeps TetA and TetB distinct and lets them differ. The graphs fix which sites are coupled. They are not nearest-neighbour graphs. In the cube graph, paths from TetA to TetB run through the Field Origin. The Triforce graph also has 12 direct cross-chamber bonds between outer tiles that share an edge.

## The answer

**About each axis of the octahedron, outside the exceptional set in Theorem 1**
- **Energies.** There are exactly three vortices and three antivortices, paired at three energies, one in each of the intervals separated by the two corner energies.
- **Empty axis.** Every vortex is zero at the Field Origin's centre and at the octahedron's two vertices on the axis.
- **Current.** The current is $I = (E - \Delta_f - 2h)\lvert\rho\rvert^2$, where:
  - $\rho$ is the amplitude on each vertex of the Field Origin's equatorial ring;
  - $h$ is the hopping along the octahedron's edges.
- **Locking.** The eight corner amplitudes are phase locked to the ring. The circulation runs through the Field Origin, around its empty centre.
- **Without the Field Origin's octahedron nothing circulates,** in this graph, where TetB is reached only through the Field Origin. If the cube's edges are added, the corners can circulate on their own.

**Waves.** Read as modes of a network of coupled oscillators:
- **A vortex is a rotating wave.** A quarter turn with a top–bottom flip equals a fixed delay, so the pattern turns once per period.
- **A pair makes a standing wave.** A vortex plus its antivortex oscillates in place and carries no current.
- **In the quantum reading, nothing visibly rotates.** A stationary state's density and currents are constant, and the quarter turn is only a phase.

**Time reversal.** Every vortex level is shared with its antivortex. The theorems say which circulating states exist. Which one the system is in is set by its initial state, or by something that breaks time reversal.

**Context.** That the Walsh–Hadamard functions are standing waves is established mathematics. They are the eigenmodes of the Boolean cube: the eigenvectors of its Laplacian, with eigenvalue 2|S| (O'Donnell, *Analysis of Boolean Functions*, Cambridge University Press, 2014). Each one is real, so on its own it carries no current. What the proof adds is that the cube's symmetry combines degenerate modes into circulating states.

**About each leg (the Triforce faces):**
- **Six vortices on W′.** For generic parameters each of the six stationary modes carries equal currents around the three outer tiles of the selected star point. The centre and both medial sites on the leg have zero amplitude.
- **Four winding dimensions on W.** A 2×2 matrix appears twice and gives the energies in closed form. Whether every combination of them circulates depends on the parameters.

## Reading the bond diagram

![Bond currents for the cube and Triforce graphs](vortex_figure.png)

**Figure 1.** Arrow widths encode current magnitudes. Panels (a) and (b) show one cube state from two directions. Here $h=0$, so all current crossing the cut passes between corners and equatorial sites. Panel (c) shows the three exchanges around a Triforce tip.

[Diagram source](../../research/diamond-tetrad-lattice/pixel-vortex/make_vortex_figure.py). A curved arrow marks the next tile in the cycle. The graph does not determine a trajectory in space.

## Why it holds

1. **The axis symmetry is exact.** A quarter turn about an octahedron axis swaps TetA and TetB, so when they differ it is not a symmetry. The rotoreflection is: a quarter turn plus a top–bottom flip. A 120° turn about a leg is a symmetry in every case.
2. **Winding forces an empty axis.** A state that picks up a phase under the symmetry must vanish wherever the symmetry leaves a point in place. All sites on the chosen axis have zero amplitude.
3. **Conservation makes the current well defined.** In a stationary state the current is conserved at every site, so the same total crosses every half-plane bounded by the axis.
4. **The cube graph reduces to a 3×3 problem.** About an octahedron axis it is solved exactly, for all parameters. This gives the energies, the locking of the corners to the ring, and the current in closed form. The octahedron's edges leave the energies unchanged and add $-2h\lvert\rho\rvert^2$ to the current.
5. **The Triforce splits by symmetry.** The winding space about a leg is 10-dimensional, and representation theory splits it into two parts:
   - **W′ (6 dimensions):** each stationary winding eigenstate carries a ring current for generic parameters. This is certified by exact polynomial calculations over $\mathbb Q(i)$ and $\mathbb Q(\omega)$, written without any computer-algebra system.
   - **W (4 dimensions):** it lives on the star points. There the Hamiltonian is two copies of one 2×2 matrix, which is why its energies are doubled.

## What it does not claim

- That the GFD field occupies these states.
- That these models are the field's dynamics. The theorems concern the stated graphs and class of models.
- That anything braids.
- That the currents are persistent in the equilibrium sense. Every vortex level is shared with its antivortex.
- That linear models capture the Field Origin. In GFD it is nonlinear, non-analytic at zero field.
- Anything about flow along the axis. In GFD's hourglass picture, that is the through-flow at the throat; the graph fixes the bond currents.

## Contents

| File | Contents |
|---|---|
| [`vortices_of_the_stellated_octahedron.pdf`](vortices_of_the_stellated_octahedron.pdf) | Discrete graph proof and bond diagram |
| [`vortices_of_the_stellated_octahedron.tex`](vortices_of_the_stellated_octahedron.tex) | LaTeX source |
| [`verify_vortices_stellated_octahedron.py`](verify_vortices_stellated_octahedron.py) | 81 checks: 54 exact certificates (pure Python, no computer algebra) and 27 symbolic checks in all parameters (sympy) |
| [`verify_output.txt`](verify_output.txt) | Output of the original 81 checks |
| [`referee_review.md`](referee_review.md) | Internal referee review and the response to each point |
| [`vortex_figure.png`](vortex_figure.png) | Bond currents of exact vortex states |

[Lean source](lean/BondCurrents.lean) · [Lean coverage](LEAN_AUDIT.md)

## Reproduce

```
python verify_vortices_stellated_octahedron.py
pdflatex vortices_of_the_stellated_octahedron.tex
pdflatex vortices_of_the_stellated_octahedron.tex
(cd lean && lake build)
```

## Related

- **Synthesis:** [Proof 25 — Convergence of the Tetrad and Collective Flywheel Geometries](../tetrad-flywheel-convergence/). It joins the geometry and vortex constructions and states the shared premises explicitly.

- [Research note and theorem](../../research/diamond-tetrad-lattice/vortex-theorem/THEOREM.md), with the earlier numerical work.
- [The Gram matrix of the tetrad equation](../gram-matrix-tetrad-equation/): TetA and TetB as the two roots, and the stellated octahedron's symmetry.
- [The Walsh eigenmodes of the cube](../walsh-eigenmodes-of-the-cube/): the vortices are made of the T₂ (vector and bivector) modes.
- [The coupling algebra](../../research/coupling-algebra/), [the Triforce synthesis](../../research/faces/enterprise_triforce_synthesis.md) and [TetA and TetB as one vortex](../../research/vortex-hourglass/): the framework context for the bond set, the sub-channels and the hourglass.
