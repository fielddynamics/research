# DNA: a Vortex Filament, a Tuned Chain and a 64-Address Register

*Exploratory programme · Gravity Field Dynamics (GFD) · Field Dynamics Research · December 2026*

`dna` `genetic-code` `vortex-helicity` `supercoiling` `walsh-hadamard` `closure-read` `exploration`

---

## What this explores, and why it matters

GFD treats the field as information, organised on a fixed geometry: a cube holding a stellated octahedron, whose faces subdivide into 16 subchannels each, 64 addresses in all ([Proof 23](../../../proofs/recursive-triforce-closure/)), read by a three-sweep Walsh–Hadamard transform ([Proof 26](../../../proofs/recursive-field-closure-response/)). Living cells also run on a 64-address register: the genetic code. DNA is a twisted double filament sitting in strong electric fields, vibrating all the time.

So it is fair to ask what DNA looks like in the framework's own language: **vortices, registers, reads and tuning.** This folder asks that in three parts, and answers each part with a calculation, not a picture alone:

1. **Is DNA a vortex filament?** Its topology obeys the same identity as a vortex tube's helicity, and the twist it stores is enough to open its weakest pairs.
2. **Is a sequence a tuning?** Each base pair sets a local vibrational frequency, so a sequence is a map of frequencies. The genetic code follows that map.
3. **Is the code GFD's register?** It shares the count (4³ = 64) and the read's Walsh language. It does not follow the specific rotation that gives GFD its 21.

Why it matters: these are the places where "DNA as an antenna tuned to the field" can be tested rather than asserted. Where the answer is yes, it is a fact about DNA that the vortex picture predicts. Where it is no, the result says which link is still missing.

**Status.** This is exploration [E]. Every number below is computed by the scripts in [`scripts/`](scripts/), with the null comparison fixed before the test was run. Physical parameters come from the published literature cited at the end. Nothing here is evidence about gravity on its own, and nothing here changes the framework's proofs.

---

## Part 1. DNA winds like a vortex filament

![DNA winds like a vortex filament](figures/01_supercoil_vortex_helicity.png)

The two strands of a closed DNA loop are linked a whole number of times, Lk. That number splits into two geometric parts: the **twist** Tw (how often the strands wind round each other) and the **writhe** Wr (how often the axis coils on itself):

$$\mathrm{Lk} = \mathrm{Tw} + \mathrm{Wr}\qquad\text{(Călugăreanu, White, Fuller)}.$$

This is exactly the identity Moffatt and Ricca used for a vortex tube carrying flux Γ: its helicity is H = Γ²(Wr + Tw). The same topology governs a smoke ring with a twisted core and a supercoiled plasmid.

**The check.** [`vortex_helicity.py`](scripts/vortex_helicity.py) builds closed supercoiled ribbons and computes the three numbers *separately*: Lk from the Gauss linking integral of the two strands, Wr from the Gauss self-integral of the axis, and Tw from the strand's rotation about the axis.

| Coils | Extra strand turns | Lk | Tw | Wr | Tw + Wr |
|---|---|---|---|---|---|
| 6 | 0 | 0.000 | +2.155 | −2.156 | 0.000 |
| 6 | +10 | +9.998 | +12.154 | −2.156 | +9.998 |
| 10 | −5 | −5.001 | +0.531 | −5.532 | −5.001 |
| 10 | +20 | +19.981 | +25.515 | −5.532 | +19.982 |

Twist and writhe trade freely, but their sum is the integer, within 0.02. Coiling the axis (writhe) costs twist one for one, as in a vortex tube that buckles into a helix.

**What a vortex does with stored helicity.** In an ideal fluid, helicity can change only when vortex lines reconnect. In the cell the same role is played by the topoisomerases, enzymes that cut a strand, pass it through and rejoin it: the only way to change Lk. Cells use them to keep their DNA **negatively supercoiled**, storing helicity.

![Stored helicity can pay to open A·T steps](figures/02_supercoil_energy_opens_the_helix.png)

Using the measured supercoiling energy G = (1100 RT/N) ΔLk², the energy released by opening one more base pair in a 5,000 bp loop is:

| Supercoiling σ | Stored | Released per base pair opened |
|---|---|---|
| −0.03 | 28 kcal/mol | 0.37 kcal/mol |
| **−0.06 (typical in bacteria)** | **111 kcal/mol** | **0.74 kcal/mol** |
| −0.09 | 249 kcal/mol | 1.11 kcal/mol |

Unstacking an A·T step costs about 0.6–1.0 kcal/mol, a G·C step about 1.8–2.2. So at normal supercoiling the stored helicity can pay to open the A·T-rich stretches and not the G·C-rich ones. That is where DNA is observed to open in living cells, at replication origins and promoters [O].

**In the vortex picture:** the cell winds the filament against its twist, and the helicity it stores is released where the filament is softest. It does not need to be pushed open from outside; it opens where the flow is ready to.

---

## Part 2. A sequence is a map of frequencies

![A sequence is a map of frequencies](figures/03_sequence_is_a_frequency_map.png)

Each base pair is a small oscillator: its two bases can stretch apart, held by hydrogen bonds and coupled to their neighbours by stacking. [`sequence_tuning.py`](scripts/sequence_tuning.py) uses the standard Peyrard–Bishop–Dauxois model of this motion with published parameters:

- An A·T pair (two hydrogen bonds) vibrates in a band at **1.20–1.30 THz**.
- A G·C pair (three hydrogen bonds) vibrates at **2.41–2.46 THz**.
- In a mixed sequence each mode is confined to about **3–4 base pairs** (median width, 400 bp chains at 30–70% G·C).

So a sequence does not have one note. It is a **frequency map** written along the molecule, two bases' worth at a time. In the literal sense of a radio, the sequence is the tuning: it sets which frequencies live where. (The model is the linearised chain; real spectra in water are broadened, and terahertz spectroscopy is how this is measured.)

### The genetic code reads stiff letters in two steps

![The genetic code reads stiff letters in two steps](figures/04_code_stiffness_map.png)

In 8 of the 16 boxes of the codon table, the third base does not matter: all four codons give the same amino acid (outlined). This is **Rumer's split** (1966), exactly half the code. The test, fixed in advance: are the outlined boxes the stiff ones?

| Measure of the first two bases | Outlined half minus the rest | Random 8-of-16 choices doing as well |
|---|---|---|
| G·C pairs | +1.00 pairs | 0.5% |
| Stacking free energy | +0.58 kcal/mol | 0.5% |
| Vibrational frequency | +0.59 THz | 0.5% |

**Yes.** Where the first two bases are stiff and high-pitched, the code finishes the read after two bases; where they are soft, it needs the third. Biochemistry already has an account of this, Lagerkvist's "two out of three" reading (1978): a strongly paired codon–anticodon start is stable enough that the third position is not needed. In the framework's terms it is a **coarse-to-fine read**, like Proof 26's faces → channels → subchannels, where a strong signal locks on before the last sub-read.

The read's hierarchy is also stark position by position (single-base changes that keep the amino acid, stop codons excluded):

| Base changed | Keeps the amino acid |
|---|---|
| 1st | 8 of 174 (4.6%) |
| 2nd | **0 of 176** |
| 3rd | 126 of 176 (71.6%) |

The middle base is never negotiable. One consequence: no codon codes for the same amino acid as its reverse complement, the partner strand's reading (0 of 64), because complementing always changes the middle base.

---

## Part 3. Is the code GFD's register?

![Two registers of 4³ = 64](figures/06_two_registers_of_64.png)

**The count is shared exactly.** A Triforce address is (face, child, grandchild), each one of four labels; a codon is (base 1, 2, 3), each one of four bases. Both are ordered triples over four letters, X = I³ in Proof 23's notation. This is the same mathematical object, not a coincidence of size.

**The language is shared too.** Each base carries two real chemical bits: **R**, purine (A, G) or not, and **S**, strong pairing with three hydrogen bonds (G, C) or not. A codon is then six bits, the register that Proof 26's Walsh read acts on (and the same six bits as a hexagram in the [I Ching programme](../i-ching/HEXAGRAMS_AND_THE_CLOSURE_READ.md)).

![Rumer's half of the code sits on four Walsh frequencies](figures/05_rumer_walsh_spectrum.png)

- **Rumer's split sits on four Walsh frequencies** out of 64: S1, R2, S2 and the product S1·R2·S2, each with weight ±½ ([`code_and_register.py`](scripts/code_and_register.py), A1). Random splits of the same kind need a median of 10. This is suggestive, not decisive: 7% of random splits are as sparse.
- **It has an exact register symmetry** (A2). Swapping A↔C and G↔U in the first two bases flips both chemical bits, a single translation of the register, and it always exchanges the two halves of the code. That is Rumer's antisymmetry, stated as a Walsh translation.

**Where the code and GFD's read part ways.** Two pre-declared tests asked whether the code carries the read's *specific* structure:

| Test | Result | Chance |
|---|---|---|
| A3: Triforce pointing parity (40/24) against Rumer's split (32/32), best of all 24 base-to-label matchings | 32 of 64 agree | 32 |
| A4: the closure-read rotation ω (the order-three map whose 21 orbits give G's exponent) applied to all three bases; orbits that keep one amino acid | 1 of 21 | p = 0.14 |
| A4: the same orbits keeping one half of Rumer's split | 9 of 21 | 9.5 on average |

So the code is a **register of the same kind, read in the same language, but not tuned to the same rotation.** The genetic code's own symmetry is the Rumer translation; the closure read's is ω. Neither explains the other here.

---

## What it adds up to

| Idea | Finding | Status |
|---|---|---|
| DNA as a vortex filament | Lk = Tw + Wr checked to 0.02 on closed supercoils; the identity of vortex helicity | [T] (classical theorem, checked) |
| Stored helicity opens the helix | At σ = −0.06, 0.74 kcal/mol per base pair, inside the A·T unstacking range | [D] from measured energetics; [O] where DNA opens |
| Sequence as tuning | A·T 1.2–1.3 THz, G·C 2.4 THz, modes 3–4 bp wide | [D] in the linearised model |
| The code follows the tuning | Third-base-free half is stiffer by +0.59 THz, p ≈ 0.005 | [O], with a known biochemical mechanism |
| The code as GFD's register | Same object (4³) and same Walsh language; four-frequency Rumer split | [E] |
| The code carries the closure read's ω and its 21 | No: at chance on every measure | null result |

**The open link.** The genetic code and the closure read speak the same language and differ in symmetry. A real bridge would be a map under which Rumer's translation *becomes* a symmetry of the read: for example, the exchange of TetA and TetB, the one operation in the geometry that swaps two halves exactly. That is the next test to run, with the mapping fixed before the code is consulted.

## Beyond the calculations: what is and is not known

These came up while exploring; they are recorded so the ideas stay attached to the evidence.

- **DNA sits in a strong field and vibrates.** A cell's membrane potential is about 70 mV across about 5 nm, roughly 14 MV/m. Mitochondria run at 150–180 mV. Close to the phosphate backbone, local fields are higher still. DNA breathes and has collective modes from gigahertz to terahertz.
- **DNA conducts charge, and cells use it.** Charge moves long distances through the stacked bases, and the current is broken by a single mismatch or lesion. Repair proteins with Fe₄S₄ clusters use this to find damage (Barton and co-workers). Every cell holds the whole record and checks its integrity by the circuit: a ledger that audits itself.
- **DNA is not a superconductor in the cell.** The superconductivity reported in DNA (Kasumov et al., 2001) is induced by superconducting contacts, below 1 K. A cell is at 310 K with no superconductor nearby.
- **The "fractal antenna" proposal is weak.** It was criticised as non-rigorous and circular, and a direct measurement found no intrinsic electromagnetic activity, or only activity too weak to detect. In GFD this does not matter: the framework's resonance runs through the Field Origin, not through radio waves, so DNA does not need to be an electromagnetic antenna for the tuning idea to make sense.
- **The two strands as two roots.** The strands are reverse complements, exchanged by a two-fold axis and coupled only at the base pairs on the helix axis. That echoes TetA and TetB, exchanged by parity and coupled only at the Field Origin. It is an analogy, recorded as such.
- **Chromatin as recursive closure.** DNA wraps into nucleosomes (147 bp, about 1.65 turns), then fibres, loops and chromosome territories; each level is handled as one unit by the next, like an object that becomes a pointer above its own level. Also an analogy.

## Files

| File | What it does |
|---|---|
| [`scripts/vortex_helicity.py`](scripts/vortex_helicity.py) · [output](scripts/vortex_helicity_output.txt) | V1 Lk = Tw + Wr on closed supercoils; V2 supercoiling energy against base-pair opening |
| [`scripts/sequence_tuning.py`](scripts/sequence_tuning.py) · [output](scripts/sequence_tuning_output.txt) | S1 frequency bands and mode widths; S2 the code against stiffness (three measures); S3 reverse complements |
| [`scripts/code_and_register.py`](scripts/code_and_register.py) · [output](scripts/code_and_register_output.txt) | A1 Walsh spectrum of Rumer's split; A2 its antisymmetry; A3 Triforce parity; A4 the ω rotation; A5 the read by position |
| [`scripts/make_figures.py`](scripts/make_figures.py) | Draws the six figures in [`figures/`](figures/) |

Run from `scripts/` with Python 3 and NumPy (Matplotlib for the figures):

```
python vortex_helicity.py
python sequence_tuning.py
python code_and_register.py
python make_figures.py
```

## Sources

- G. Călugăreanu, *Czech. Math. J.* 11 (1961) 588; J. H. White, *Am. J. Math.* 91 (1969) 693; F. B. Fuller, *PNAS* 68 (1971) 815. The theorem Lk = Tw + Wr.
- H. K. Moffatt and R. L. Ricca, *Proc. R. Soc. Lond. A* 439 (1992) 411. Helicity and the Călugăreanu invariant of a vortex tube.
- R. E. Depew and J. C. Wang, *PNAS* 72 (1975) 4275; D. S. Horowitz and J. C. Wang, *J. Mol. Biol.* 173 (1984) 75. Supercoiling free energy.
- J. SantaLucia Jr., *PNAS* 95 (1998) 1460. Nearest-neighbour stacking free energies.
- M. Peyrard and A. R. Bishop, *Phys. Rev. Lett.* 62 (1989) 2755; T. Dauxois, M. Peyrard and A. R. Bishop, *Phys. Rev. E* 47 (1993) R44; A. Campa and A. Giansanti, *Phys. Rev. E* 58 (1998) 3585. The base-pair chain and its parameters.
- Yu. B. Rumer, *Dokl. Akad. Nauk SSSR* 167 (1966) 1393. The 32/32 division of the code.
- U. Lagerkvist, *PNAS* 75 (1978) 1759. "Two out of three" codon reading.
- A. Yu. Kasumov et al., *Science* 291 (2001) 280. Proximity-induced superconductivity in DNA.
- J. C. Genereux and J. K. Barton, *Chem. Rev.* 110 (2010) 1642. DNA charge transport.
- M. Blank and R. Goodman, *Int. J. Radiat. Biol.* 87 (2011) 409, and the published reply, doi:10.3109/09553002.2011.626490. The fractal-antenna proposal and its critique.

## Related GFD work

- [Proof 23, recursive Triforce closure](../../../proofs/recursive-triforce-closure/): the 64 addresses, the 16 subchannels per face, pointing parity 40/24.
- [Proof 26, gravity as the response of recursive field closure](../../../proofs/recursive-field-closure-response/): the three-sweep Walsh read and the ω rotation with 21 invariant directions.
- [The hexagrams and the closure read](../i-ching/HEXAGRAMS_AND_THE_CLOSURE_READ.md): another six-bit register that does carry ω, for comparison.
- [The vortex hourglass](../../vortex-hourglass/): GFD's vortex research.
