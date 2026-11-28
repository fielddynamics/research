# Face Structure and Spin

> **Visual research edition** · DOC-10 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/08-face-structure-and-spin.md)
> The sections down to *Original treatment* are an editorial reading of the source, aligned with the formal proofs. The original page is preserved unchanged below.

![Face Structure and Spin — explanatory diagram](../diagrams/01-foundations/08-face-structure-and-spin.svg)

**In one paragraph.** A tetrahedron's four faces are its four ports. When TetB interpenetrates TetA, each face splits into a central channel and three corners, giving 16 channels per chamber. Refined once more, that gives the 64 paired addresses of the recursive Triforce. The same structure separates one temporal channel from three spatial ones. It also carries spin: transporting the frame around the cube of null directions returns vectors unchanged and **spinors with a factor of $-1$**, the 720° property of spin-½, derived exactly. Keeping TetB distinct makes the closure chiral.

## Faces, channels, addresses

Each vertex of TetB pierces the opposite face of TetA along a body diagonal, through the face's centroid. The medial subdivision splits each face into four equal triangles: three corner regions and one central region. The half-space proof derives this split as the face's core and three corner channels. The counts:

| Level | Per chamber | What it is |
|---|---:|---|
| Faces | 4 | the ports |
| Face channels | 16 | core + 3 corners per face |
| Paired leaf addresses (depth 2) | 64 | the recursive Triforce ledger |

Across both chambers the first subdivision gives 32 tile records. The 64 *paired* addresses should not be confused with the 128 raw leaves of two independently refined chambers.

**Completion rule.** In the DFP ledger, a corner activates when its vertex is read, and the central channel completes when all three corners are read:

$$X=C_1C_2C_3\qquad(C_i\in\{0,1\}).$$

This is an exact logical completion rule. It is not a wave-amplitude law.

## Three plus one

The three corner sub-channels are shared infrastructure, each appearing on three sibling faces. The central sub-channel is unique to its face and couples through the Field Origin to the partner face in the other chamber. Relative to a chosen body diagonal, this gives each tetrahedron three spatial faces and one temporal face. The proofs show the 3 + 1 split arising from three independent directions:

- **The four ports** ([mountain scale](../../proofs/sst-mountain-scale/)): a field object meets its NET Field through one temporal channel (clock rate) and three spatial channels (free fall).
- **The Walsh read** ([Walsh eigenmodes](../../proofs/walsh-eigenmodes-of-the-cube/)): one root reads exactly four of the cube's eight modes: the constant mode (time, on the null cone) and the three vector modes $x,y,z$ (space). That is TetA's 3 + 1. Field closure with both roots reads the whole spectrum.
- **The null tetrad** ([null rotation](../../proofs/g-null-rotation/)): read in spinor form, the frame's legs are a Newman–Penrose null tetrad, two real light rays and a complex-conjugate null pair.

## Spin from the closed frame

Spin-½ means a 360° rotation does not restore the state; 720° does. For a genuine spinor, $U(\theta)=\exp[-i\theta\,\mathbf n\cdot\boldsymbol\sigma/2]$ gives $U(2\pi)=-I$ and $U(4\pi)=I$. A rigid Euclidean tetrahedron returns after 360°, so the double cover must come from somewhere else. The [chiral-holonomy proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/chiral-holonomy-closed-frame/) shows where.

- **TetA alone returns vectors but not spinors.** The closed frame's eight null directions are the cube's corners. Carry the frame around any Hamiltonian cycle of the cube by uniform transport. Every cycle makes four left and four right turns of 60°, so it encloses exactly half the sphere, area $2\pi$. The holonomy is the identity on vectors and **exactly $-1$ on spinors**. That is the spin-½ sign, as a Berry phase, from the closed frame.
- **Keeping TetB, the frame never closes, and the closure has a handedness.** Transpose the steps that leave TetB corners (the Gram grid's exchange of triangles). Then no cycle closes. The turn is exactly $\arccos(-4639/6561)$ or $\arccos(-5983/6561)$, with $6561=3^8$, one value for each direction of travel. Relabelling TetA and TetB is the same as reversing direction.
- **The constitutive law controls the chirality.** Weighted by $\mu$, each step rotates by $\arctan(\sigma\tan\theta)$ with $\sigma=(x-1)/(x+1)$. The chirality vanishes at $x=1$, exactly where the chambers balance.

The [vortex proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/vortices-of-the-stellated-octahedron/) supplies the circulation: exact winding eigenstates whose current runs through the Field Origin around an empty core. About each leg, the Triforce faces carry six vortices.

**The $\hbar/2$ counts.** The original page reaches $\hbar/2$ by two face counts: $(2/8)\times2\hbar$ from temporal faces, and $(4/8)\times\hbar$ from the coupling polynomial's differences $21-17=17-13=4$. The arithmetic is exact. The holonomy result above is the stronger statement: it derives the spinor sign. What remains open is identifying that transport with the electron's own spinor, and showing that a physical throat selects a phase and carries a conserved current. Equal channel counts alone do not produce torque or lock neighbouring vortices.

## What the proofs establish

| Proof | Recorded checks | Result established |
|---|---:|---|
| [recursive triforce closure](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/recursive-triforce-closure/) | 214 + Lean | Proof 23: the canonical midpoint (Flower) lattice fits complete subdivision to depth two, giving 64 paired addresses with tetrahedral symmetry on all levels. Pointing parity splits them 40/24. Gives an explicit $A_4$-equivariant graded connection map and the $S_4$ obstruction. |
| [chiral holonomy closed frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/chiral-holonomy-closed-frame/) | 32 | Uniform transport round any Hamiltonian cycle: identity on vectors, exactly $-1$ on spinors. With TetB transposed, no cycle closes and the two exact angles make the closure chiral. The $\mu$-weighted chirality vanishes at $x=1$. |
| [vortices of the stellated octahedron](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/vortices-of-the-stellated-octahedron/) | 81 | For every tetrahedrally symmetric Hamiltonian on the stated graphs: three vortices and three antivortices per axis, with current through the Field Origin. Six Triforce-face vortices per leg. Certified exactly. |
| [flywheel tetrad geometry](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/flywheel-tetrad-geometry/) | 65 + Lean | Proof 24: cycle and row-closed flywheel frames share the tetrahedral Gram, with an orientation-aware isometry, the core 3+2 split and current reconstruction. |
| [recursive field closure response](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/recursive-field-closure-response/) | 532 + Lean | Proof 26 Rev 4: the necessity of a read, the reversible three-sweep Walsh read of the 64 addresses, 21 invariant directions in grades 1/4/16, and inventory conservation. |

## Research continuity

Related engine synthesis: **Recursive Triforce; time-face completion; vortex observables**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/08-face-structure-and-spin.md) · Git blob `4d482e51af01a0970653b1f8a6cc7e6518c77f52`.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/08-face-structure-and-spin.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

### The Four Active Channels

A tetrahedron has four faces. In field dynamics, each face is not a passive boundary but an active coupling channel, an interface through which the tetrahedral field chamber reads the state of whatever field region sits on the other side. The four faces are the four ports through which all gravitational information enters and leaves the field chamber. Nothing passes through the edges or vertices. The faces are the channels.

Now consider what happens when tetrahedral field chambers pack together to tile spacetime. Each chamber sits in three dimensional space, surrounded by other chambers. In a close packed arrangement, a single tetrahedron makes contact with twelve geometric neighbours, the same coordination number that governs sphere packing. But only four of those twelve contacts are face to face. The remaining eight are edge or vertex contacts: topologically closed, carrying no field coupling. This is the distinction that matters. Of twelve neighbours, only four are active. Four faces, four open channels, four directions through which the field propagates. The other eight contacts are sealed. They provide structural support but transmit no field information.

This is not a design choice. It is a geometric consequence of packing tetrahedra in three dimensions while maintaining field closure at every point. The same pattern appears in condensed matter: a water molecule in ice hydrogen bonds to exactly four neighbours, not twelve, because only four bonds close the local coordination shell. The gravitational field's coupling topology works the same way.

Each of the four faces decomposes further. When the dual tetrahedron, TetB, interpenetrates TetA, each vertex of TetB passes through the opposite face of TetA along a body diagonal. The penetrating vertex meets the face at its centroid, and the medial triangle theorem subdivides the face into four equal sub regions: three outer triangles at the original vertices, and one central triangle where the penetrating vertex sits. Four faces, each with four sub channels, gives $4 \times 4 = 16$ independent coupling channels per field chamber. This is the bimetric coupling constant $\beta_2 = K^2 = 16$, derived from face geometry rather than fitted to data.

The four sub channels are equal in area but different in connectivity. The three outer sub channels are shared infrastructure: each one appears on three sibling faces within the same tetrahedron. They carry spatial coupling, the face to face locking that holds adjacent field chambers together in a coherent lattice. The one central sub channel is unique to its face and couples through the Field Origin to the partner face in the opposite chamber. It carries the gravitational coupling between TetA and TetB.

This gives each tetrahedron a natural decomposition: three spatial faces and one temporal face. The temporal face, the base of the tetrahedron, opposite the apex that sits on the body diagonal, is the face that couples through the Field Origin to the dual chamber. In the tetrad formalism of general relativity, this is the 3+1 decomposition: three spatial directions plus one temporal direction. In field dynamics, it is not a gauge choice or a mathematical convenience. It is forced by the face structure of the tetrahedral field chamber. Three faces look outward into space. One face looks inward through time.

---

### Spin

Everything in the universe rotates. Stars spin. Galaxies spin. Electrons spin. Angular momentum is not a special property that some objects happen to have. It pervades physics at every scale, from subatomic particles to galaxy clusters. Einstein and Cartan showed in 1922 that spacetime geometry and intrinsic spin are intimately connected: where there is torsion in the geometry, there is spin in the matter. (Einstein, 1928; Cartan, 1922) The question is not whether things spin. The question is why they all spin the same way.

Here is what "spin-1/2" means. When you rotate an ordinary object, a ball, a book, by 360 degrees, it returns to its original state. One full turn and you are back where you started. An electron does not work this way. Rotate an electron by 360 degrees and it is not the same as before. You must rotate it by 720 degrees, two full turns, to return it to its original state. This bizarre property, confirmed in every experiment ever conducted on fermions, is what physicists mean by spin-1/2. The "1/2" refers to the fact that the particle's intrinsic angular momentum is $\hbar/2$, exactly half the fundamental quantum of angular momentum. No classical object behaves this way. Yet every electron, every quark, every neutrino does.

The dual tetrahedral field topology explains both why things spin and why the fundamental spin is 1/2. It does so through two independent routes that arrive at the same answer.

#### Route 1: The Vortex Aperture

Think of an hourglass. Sand flows from the upper chamber through a narrow neck into the lower chamber. The neck is not a wall, it is a passage. Angular momentum in the stellated octahedron works the same way. It flows through both tetrahedral chambers, TetA and TetB, passing through the Field Origin that connects them. At the Field Origin itself, the rotational component vanishes, but angular momentum continues through, like sand through the neck.
How much angular momentum passes through? The answer is determined by the face structure. The stellated octahedron has 8 faces in total: 2 temporal faces (one per chamber, pointing inward toward the Field Origin) and 6 spatial faces (three per chamber, pointing outward into space). Each tetrahedron carries quantized angular momentum $\hbar$ through one closed circuit of its 4 faces, so the dual system carries a total of $2\hbar$. But only the 2 temporal faces point toward the vortex eye at the Field Origin. The 6 spatial faces carry orbital angular momentum that does not pass through.
The observable intrinsic spin is the temporal fraction of the total angular momentum:

$$

S = \left(\frac{2}{8}\right) \times 2\hbar = \frac{\hbar}{2}

$$

The 2 in the numerator counts temporal faces. The 8 in the denominator counts total faces. The $2\hbar$ is the total angular momentum of both chambers. Every number is fixed by $K = 4$ and $D = 3$.
#### Route 2: The Coupling Polynomial

The coupling polynomial $f(K, s) = 1 + Ks + K^2$ encodes the complete field dynamics of the stellated octahedron. It evaluates to three structural values: $f(+1) = 21$ in the TetA sector, $f(0) = 17$ at the Field Origin, and $f(-1) = 13$ in the TetB sector. The differences between these values reveal the face channel structure.

From TetA to the Field Origin: $21 - 17 = 4$. These are the face channels that require spatial extent in our sector, they vanish at the origin. From the Field Origin to TetB: $17 - 13 = 4$. These are the face channels belonging to the dual sector. The total face contribution across both sectors is $4 + 4 = 8 = 2K$.

An observer in our (3+1) spacetime occupies one of the two coupled sectors. That observer has access to one sector's face channels: 4 of the 8. With quantized angular momentum $\hbar$ per closed circuit through $K = 4$ faces:

$$
S = \left(\frac{K}{2K}\right)\times \hbar = \left(\frac{4}{8}\right)\times \hbar = \frac{\hbar}{2}$$

The intermediate numbers differ from Route 1. Route 1 uses $2/8 \times 2\hbar$. Route 2 uses $4/8 \times \hbar$. But both arrive at $\hbar/2$. Their agreement from independent starting points, one counting faces geometrically, the other reading coupling channels algebraically from the polynomial, is a self consistency check on the topology.

#### Why 720 Degrees

The factor of 1/2 has a direct geometric explanation. The stellated octahedron has two chambers. A 360 degree rotation brings TetA back into alignment but leaves TetB out of phase. A second 360 degree rotation realigns both. This is exactly the $SL(2,\mathbb{C})$ double cover that spinor theory requires: each tetrahedron realises one sheet of the cover, and a full cycle through both sheets requires 720 degrees. The topology does not merely produce the value $\hbar/2$. It produces the 720 degree periodicity that defines what spin-1/2 means.
The face structure couples fields. The face structure separates space and time. The face structure produces spin. It is one geometry doing three jobs.

### References

Einstein, A. (1928). Riemann Geometrie mit Aufrechterhaltung des Begriffes des Fernparallelismus. Sitzungsber. Preuss. Akad. Wiss. Phys. Math. Kl. 217, 224.

Cartan, E. (1922). Sur une generalisation de la notion de courbure de Riemann et les espaces a torsion. C. R. Acad. Sci. (Paris) 174, 593.
