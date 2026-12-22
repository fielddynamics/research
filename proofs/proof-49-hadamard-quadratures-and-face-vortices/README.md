# Proof 49 · Hadamard quadratures, face vortices and the shared-edge obstruction

[Complete proof with addendum and figures](proof.pdf) · [Source](proof.tex) · [Addendum](addendum.tex) · [Diagrams](diagram.tex) · [Checks](verification.txt) · [Lean coverage](LEAN_AUDIT.md)

[Proof 16](../vortices-of-the-stellated-octahedron/) measures the exchange between two sites. Can three such readings locate an eye inside a triangle? Yes, once we specify affine interpolation, a common negative hopping and three currents directed around the triangle. The unique zero is the weighted average of the vertices, each weighted by the current on the opposite bond. The interpolated current recovers tangential line integrals. A physical flux across a side requires additional information.

## Reading the argument

| Pages | Question | Result |
|---|---|---|
| 1–3 | What does a bond tell us? | Real quadratures determine the current. The affine field gives a precise planar eye criterion and a weak nodal balance on the equilateral octahedron. |
| 4–5 | Can the six vertices carry both patterns? | All eight eyes force alternating equator signs. The signed sum can still be positive. The instantaneous and all-time thresholds refer to one two-mode family. |
| 6–9 | What changes on separate tip and core cycles? | The conforming triangular contact model requires 33 sites. The stationary uniform-hopping witness needs medial detuning. The two-frequency solution has a separate bound. |
| 10–15 | Which model carries the current? | The text compares mass, contact and carrier laws and distinguishes the two branches of the reduced problem. The overlap matrices alone leave the origin response free. |
| 16–17 | What if the axis sites are vertices? | The first 31-site example has a different winding pattern. The scope and references close the main text. |
| 18–22 | Can the hybrid recover the chamber signs? | The addendum gives the chamber-pattern example and the conditional 31-site minimum. It constructs a full 77-site carrier state, then treats preparation and kernel limits. |
| 23–24 | What do the currents look like? | The first two diagrams compare edge currents and planar reconstruction, then show the eight tips and two medial cycles of Theorem VI. |
| 25 | How does the simulator display circulation? | The [white flywheel plate](circulation.pdf) uses the [Stage VII state](../../research/hadamard-null-cone-vortex-flywheel/SUSTAINED_TRIFORCE_FLYWHEEL.md) from Eight-Vortices.html. The tip signs follow the vertical coordinate. The two cyan rings indicate the sense of the medial cycles. |

The 31 and 33 counts refer to different allowed site sets. The 77-site model introduces 44 intermediate sites with their own amplitudes. Neither the circulation nor the interpolation fixes particle paths in three dimensions. [Proof 50](../proof-50-triforce-coupling-ratio/) tests the extra calibration needed for the strength ratio.

## Reproduce

The [white-background plate](circulation.pdf) is supplied as vector artwork. The proof embeds a [high-resolution PNG](circulation.png) for fast mobile rendering. To regenerate it, run the [figure source](make_plate.mjs) with Node.js 18 or later, then export with Inkscape and DejaVu Sans installed.

```sh
node make_plate.mjs > /tmp/gfd-circulation.svg
inkscape /tmp/gfd-circulation.svg --export-text-to-path -o circulation.pdf
inkscape /tmp/gfd-circulation.svg -w 2984 -o circulation.png
```

The generator rebuilds the 104-bond Stage VII Hamiltonian, checks the eigenvector at energy 11/10, and evaluates the 24 tip currents and eight horizontal medial currents. It uses the simulator's orthographic view, tip separation and seeded texture. Enlarged rings and streaks show the sense of circulation. Their radii and apparent density have no physical scale.

Run from this folder with Python 3.10 or later, SymPy (tested with 1.14), pdfLaTeX and Lean 4.36.0.

```sh
python verify_all.py
pdflatex -halt-on-error proof.tex
pdflatex -halt-on-error proof.tex
cd lean
lake exe cache get Mathlib.Tactic
lake build
lake env lean HadamardVortices.lean
```

The runner counts 25 reported check groups, including the addendum and diagram checks. Internal loop iterations do not add to the count.

| Script | Groups | Checks |
|---|---:|---|
| [verify.py](verify.py) | 6 | Quadratures, nodal balance, sign patterns, Walsh blocks, stationary and evolving states |
| [checks.py](checks.py) | 9 | Contacts, masses, static branches, explicit carrier control, weak balance and port measurements |
| [verify_minimum.py](verify_minimum.py) | 1 | Exact hybrid and uniform comparisons. Its sufficient time-dependent bound is separate from the sharp bound of Theorem VII. |
| [verify_affine_eye.py](verify_affine_eye.py) | 3 | Centroid geometry, general affine identities and sign controls |
| [verify_extension.py](verify_extension.py) | 3 | The 31-site hybrid, parameterized carrier and step currents. The signed square root amounts to changing the contact basis. Positive-root controls test both sides of one half. |
| [verify_diagrams.py](verify_diagrams.py) | 3 | Worked triangle, alternating equator and eight-tip diagram |
