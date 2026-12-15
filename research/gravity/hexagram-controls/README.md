# Study 16 · The I Ching and the 17 sign controls

[Illustrated study](study.pdf) · [64 hexagrams](hexagrams.csv) · [Seven marks and their switch recipes](orientation.csv) · [30 Python tests](test_bridge.py) · [Test log](checks.txt) · [Results](results.txt)

**[T] In the I Ching research's finite-field coordinates, the four signs reversed by switch 0 pick one orientation of the 24 exterior hexagrams. All 17 switches together pick the opposite orientation.** The other 16 switches together reverse all 24 and preserve all 40 shared records. These statements concern sign patterns on labels. Page 5 describes the change of basis required to compare operators on amplitudes.

Start with Water below Mountain, written 010 001 from the bottom up. Move the upper trigram down and put the XOR of the two above it. Repeating that turn gives three hexagrams with Singer position 1. Exchange upper and lower in each of the three to get position 8. The grid on page 1 shows all four exchanges.

| Normal | Example in lower / upper order | Switch 0 | All 17 switches |
|---|---|---:|---:|
| 100 | Water / Mountain | 1 | 8 |
| 001 | Water / Lake | 4 | 11 |
| 111 | Wind / Fire | 14 | 7 |
| 010 | Mountain / Thunder | 16 | 2 |

## Why the binary checks work

Use the [self-dual normal basis](../../exploratory/i-ching/ICHING_FINITE_FIELD_RECIPROCITY.md) and the primitive cubic of [Proof 35](../../../proofs/hadamard-gravity/). For $X=a+\omega b=t^k$, write $i=k\bmod 21$ and choose $t^{27}=\beta$. The XOR turn, trigram exchange and simultaneous rotation of both strings act on positions by $i$, $8i$ and $16i$ respectively. The Singer step adds one. The map $i\mapsto-i$ used to decode [Study 15](../origin-controls/) is another operation. Substituting trigram exchange for that reversal loses one observable bit.

For independent trigrams $a,b$, the plane through $0,a,b,a+b$ has binary normal

$$n=(X^9)^3=X^{27}=\beta^i.$$

Page 3 derives this from the plane polynomial. The normal is exactly the field element in Study 15's parity column $(1,\beta^i)$. In the normal basis a plane misses mark $u$ precisely when $n\cdot u=1$. The four selected normals sum to zero and the constant parity check vanishes. Their orientation masks therefore belong to the code. For each mark, the seven pairs allow 128 choices of representatives before selecting four. We test all 128 choices for all seven marks. The table uses the rotation-invariant choice $\{1,4,10,13,14,16,19\}$.

For Heaven the first mask is $M=\{1,4,14,16\}$ and its partner is $8M=2M$. Write $m$ for the binary polynomial supported on $M$ and $h$ for the sum of all 21 monomials. In the cyclic ring modulo $z^{21}-1$, the all-switch output is $m(h+m)=m^2$ because $mh=4h=0$. Squaring doubles the exponents. The observed partition survives all nine combinations of normal root and cubic conjugate tested here.

## What changes when we take the Hadamard read

On the 22 normalized orbit indicators, exchange each pair of orientations for its normalized difference and sum. Use the [common vector](../../exploratory/i-ching/COMMON_MODE_AND_SHARED_ZONE_PROOF.md) to remove one direction. Merely dropping Earth below Earth would discard a different vector. The resulting 21 coordinates split into 13 shared contrasts, four exterior sums and four exterior differences.

With $F$ the common projector, $S$ the exchange restricted to the exterior and identity elsewhere, and $P=(I+S)/2$, the [orientation character](../../exploratory/i-ching/ORIENTATION_CHARACTER_AND_SEED_DUAL.md) has an explicit realization of the coupling polynomial

$$\operatorname{tr}\big[(P-F)+s(I-P)\big]=17+4s.$$

At $s=-1$ four differences change sign and all 21 coordinates survive. Projecting away both exterior sums and differences separately retains 13. These are different operations. We exhibit an isometry for this family of masks. Equivalence of the full Walsh dynamics and physical selection of the routing remain open.

## Why the two address columns matter

The [Tetrix gate tables](../../exploratory/i-ching/tetrix-gates/) pair lines directly, with the atlas digit $2a_j+b_j$. The field unit has atlas digit 2. Read those three coordinates directly as coefficients in the Singer power basis to get the direct position. The first two successive masks then select heights 2 and 6, followed by 1 and 3. A line rotation and a Singer advance agree on that first move. A third mask leaves nine directions under rotation and ten under Singer advance.

The field position instead expands each trigram in the normal basis before taking the discrete logarithm. Heaven below Earth moves from 20 to 0. Of the 39 nonzero addresses surviving the first two direct masks, only 27 are in the [Heaven–Earth shared zone](../../exploratory/i-ching/SHARED_ZONE_HEXAGRAM_READ.md). Equal counts alone cannot identify a filling order. The grid uses the field position throughout. Neither position is a traditional hexagram number.

## Reproduce

Keep the other gravity studies alongside this folder. Python 3.10 or later with NumPy and SymPy runs the checks. The first two reconstruct the address and gate tables and compare SHA-256 digests with the [source CSVs at a5deb63](https://github.com/fielddynamics/research/tree/a5deb63/research/exploratory/i-ching/tetrix-gates). The remaining tests include independent arithmetic in two field bases, every Walsh sign, all 64 addresses and the full common-mode projection. Run from this directory.

    python3 -B bridge.py > results.txt
    python3 -B -m unittest -v > checks.txt 2>&1
    python3 -B plot.py
    pdflatex -halt-on-error study.tex
    pdflatex -halt-on-error study.tex

The final two commands require LaTeX with TikZ and Latin Modern. This is a finite algebra study. It supplies no historical attribution, energy scale or calibration of the electromagnetic or gravitational couplings.
