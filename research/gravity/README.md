# Gravity research · closure, Frobenius and the 28 channels

This folder collects exploratory calculations following [Proof 35](../../proofs/hadamard-gravity/). Start with the [seven-by-four chart](frobenius-balance/seven-groups.pdf) and the [audit of the supplied algebra tests](exploratory-algebra/).

**[320 years before Pascal · The Chinese triangle and the I Ching](../exploratory/i-ching/pascal-synthesis/)** brings together Studies 16–22. The [illustrated synthesis](../exploratory/i-ching/pascal-synthesis/Chinese-Triangle-and-the-I-Ching.pdf) traces the 64 paths to a signed circulation and proposes a local measurement of the capacity needed to excite it.

**What the seven groups explain.** A balanced unit load on seven equal groups of four paths has quadratic cost $1/28$. Balancing the seven group totals alone still allows a load on just one channel in each group, with cost $1/7$. The experiments ask what can equalize all four members.

| Study | Question | Finding |
|---|---|---|
| [01 · Frobenius reflection](frobenius-closure/) | Which seven directions are fixed? | Squaring coordinates and raising a field element to the eighth power fix different planes. |
| [02 · From 28 to 21](frobenius-scale/) | How do the two inventories line up? | Seven norm labels connect four objects to three projective positions per label after marking a cube frame. |
| [03 · Isolated cell](frobenius-action/) | Can all 28 readings coincide? | A four-coordinate origin drive misses four channels. Chamber parity opens them. Long-time balance depends on preparation. |
| [04 · Port switching](frobenius-balance/) | Can one scalar input produce balance? | Independent switching on three axes suffices under a stated stochastic model. A nonlinear fixed-energy comparison comes very close. |
| [05 · Nine orbits and the binary shear](exploratory-algebra/) | What follows from the supplied 50 checks? | Sevenfold averaging equalizes the rows. A further shear and class averaging reduce the excess cost by a factor of 49 per round. |
| [06 · Choosing a route](singer-routing/) | Can local comparisons select the 21-cycle? | Two mirror routes survive the stated rules. Reversing the turn splits the cycle into 14 and 7. A second four-point mask recovers all seven missing intensities. |
| [07 · From return to route](return-to-route/) | Can Proof 31 implement the cycle? | A fixed reference leaves a symmetry obstruction. With selectable references, eight pair operations implement both additions. Three observations select the two mirror routes among 54 candidates. |
| [08 · The paired core](paired-core/) | Can the octahedral return compare two labels? | Opposite core sites exchange the symmetric edge signals. Three extra phase channels suffice and are necessary in the stated one-return model. |
| [09 · Clock alignment](clock-alignment/) | What survives a timing mismatch? | At unit hopping the full interface has no exact common return. With projection after each comparison, four steps isolate the uniform contrast, whose first-order responses remain 17 and 13 for equal gains. |
| [10 · Coherent memory](coherent-memory/) | Can a comparison reuse its stored signal? | In 20 of 72 sign and clock cases, 13 independent inputs leave storage empty. In all 72, only the uniform direction returns with its original amplitude. |
| [11 · Reading circulation at the Origin](origin-read/) | Which spatial phases reveal the encoded signal? | Balanced Hadamard signs uniquely maximize the weakest fourth-order response up to phase. Three coherent shift settings recover 20 relative amplitudes. |
| [12 · The missing common amplitude](common-amplitude/) | Can the central signal complete the read? | A transient scalar sample completes the 20 relative amplitudes. Two shifts suffice with both comparisons. The eight-ring vortex current alone cannot determine a complex amplitude. |
| [13 · One fixed network](free-read/) | Can free propagation replace external shifts? | A three-unit periodic model gives 17 independent readings at the source and 21 at a neighboring scalar center. For an incoherent ensemble, 21 timed power averages at a neighbor recover all 21 intensities. The wiring and preparation remain assumptions. |
| [14 · Removing interference](sign-averaging/) | Can we recover the powers of a coherent input? | Exactly 24 real sign settings suffice for universal cancellation. Proof 35’s shifted reflections implement the schedule under external control. Free evolution cannot implement the same map while preserving all powers. |
| [15 · The 17 retained controls](origin-controls/) | Do the Field Origin positions generate the sign code? | The 17 retained shifts give unique recipes. Reading on the same positions loses one bit. The reflected positions recover all 17. Two consecutive masks retain 13 directions. |
| [16 · I Ching and the 17 controls](hexagram-controls/) | What do the binary checks measure on a hexagram? | Each independent trigram pair gives a plane normal. In field coordinates, switch 0 and all 17 switches select opposite orientations of the 24 exterior records. |
| [17 · How the I Ching routes 28 channels](trigram-routes/) | Can Walsh and the marked gates balance an uneven input? | On skew channels they act by reciprocal and XOR. A minimal schedule of 56 equally weighted settings balances every input. Heaven alone leaves six orbits. |
| [18 · What crosses from TetB to TetA?](tetb-transfer/) | Which inner-cell signals reach the detector? | Twelve contact Hadamards realize the torsion basis. With a stated input map, four exchange sums can be recovered and a signed signal transfers completely while the ports stay silent. |
| [19 · Eight vortices, one core, one throat](native-transfer/) | Does changing TetA occupation measure throat flow? | The single-vertex example changes occupation at fixed outlet flux. Removing lateral contact stops the isolated pattern. |
| [20 · Does the dual tetrad select the Pascal pattern?](pascal-selection/) | Does the action force Walsh confinement and direct cancellation? | Oriented volume satisfies both. A stationary registered response fails both under the Study 18 map. Three distinct preparations isolate the volume direction. |
| [21 · One fixed interface, three comparisons](tetrad-comparisons/) | Can one interaction generate all three comparisons? | The aperture reflections cycle the required pairs. A proposed reciprocal coupling selects the signed volume at zero frequency away from one resonance per routing. |
| [22 · What drives the signed aperture mode?](aperture-source/) | Can the opposite orientations of TetA and TetB excite it? | The linear amplitude is conserved. A proposed local vacancy sensitive to face differences transfers a directional load into the signed mode at fourth order. |

The distinction between **energy**, **bond current** and **normalized power share** is essential. For a unit load the excess above $1/28$ is exactly the squared distance from equal shares. Physical identification of this cost with the correction to the inverse electromagnetic coupling remains open. Neither a sign switch nor a binary shear is selected by Proof 35. The results here leave its conditional gravity conclusion unchanged.

## Reproduce

Each directory has a README and its own test output. Keep all twenty-two directories together. From this directory run

    python -B verify_all.py

This runs 642 unit tests across the twenty-two studies, the supplied script unchanged and the independent 50-item audit. The overlapping checks are reported separately. The long numerical schedules and figures can be regenerated as described in [study 04](frobenius-balance/). Python 3.10 or later is required with NumPy, SciPy, SymPy and mpmath. Use Matplotlib for the figures.

Study 22 · 28 December 2026 · Based on fielddynamics/research revision c2e52a9.
