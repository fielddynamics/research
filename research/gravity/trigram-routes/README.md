# Study 17 · How the I Ching routes 28 channels

[Illustrated report](study.pdf) · [28 channel labels](channels.csv) · [56 settings](schedule.csv) · [Exact Python calculations](routes.py) · [30 tests](test_routes.py) · [Checks](checks.txt) · [Results](results.txt)

**[T] On the exchange-odd part of the 64 hexagrams, the existing Walsh read and orientation gates act as permutations of pairs of trigrams.** A field reciprocal on both endpoints realizes the Walsh read. XOR on both endpoints realizes a marked orientation gate. This provides a way to follow all 28 channels through the full three-sweep transform.

**[D] For repeatable unit inputs in this sector, 56 equally weighted settings give exactly $1/28$ average power at every output.** This is the minimum number of settings for universal balance by endpoint permutations. It assumes control of the marks and a detector that averages powers. Restricting the read to Walsh and Heaven alone preserves the Earth–Heaven channel forever.

## The two descriptions of the read

[Study 16](../hexagram-controls/) maps the seven differences between oppositely ordered XOR triples to seven binary plane normals. Four differences change sign for each nonzero mark, producing the trace $17+4s$ on the 21 contrasts. The full Walsh transform acts on the differences by the seven-by-seven matrix in [results.txt](results.txt) divided by two. Its squared entries are exactly $(m\cdot n)/4$ with a binary dot product. Thus the same 28 incidences used for the sign controls are the nonzero transition entries. Reversing any combination of orientations leaves the power table unchanged.

A different basis makes the action on all 28 skew directions particularly simple. Use the [signed shifts](../../exploratory/i-ching/WALSH_SKEW_CHANNEL_ACTION.md) $A_{d,k}e_b=(-1)^{k\cdot b}e_{b+d}$ for $d\cdot k=1$. Each channel is a superposition of four elementary trigram differences. For distinct endpoints $a,b$ set

$$d=a+b,\qquad k=d^{-1}+a\times b.$$

Here addition means XOR, the cross product uses binary cofactors and the inverse uses the [self-dual normal basis](../../exploratory/i-ching/ICHING_FINITE_FIELD_RECIPROCITY.md). Extend inversion by fixing zero. Page 3 derives the two rules

| Register operation | Channel coordinates | Endpoint coordinates |
|---|---|---|
| $W(X)=HX^\top H$ | $(k,d)$ | Invert each endpoint |
| [Orientation gate](../../exploratory/i-ching/ORIENTATION_CHARACTER_AND_SEED_DUAL.md) $S_u$ | $(d,k+u\times d)$ | XOR each endpoint with $u$ |

The register has two different 28-dimensional spaces. This study uses $X^\top=-X$. Right multiplication by the normalized trigram Hadamard matrix $H$ carries it onto $WX=-X$. The two projectors differ, as test 03 verifies. The new phase coordinate is $k=d\,k_{\rm old}^2$ in the [Study 02 Frobenius convention](../frobenius-scale/). Twenty-one of the 28 pairs change phase labels.

## Which routes exist?

A step means applying $S_u$ and then $W$. With Mountain, Water and Thunder as available marks the endpoint permutations generate the symmetric group on eight objects. The calculation enumerates the group and independently checks its order with SymPy. A single endpoint permutation cannot have an orbit of length 28 on pairs. Its order would have to be divisible by both 7 and 4, whereas a 7-cycle on eight objects leaves only one fixed point.

With all marks available the shortest sequence for multiplying endpoints by $\beta^{-1}$ has eight steps. In time order their marks are Mountain, Water, Water, Mountain, Thunder, Lake, Wind and Water. With only Mountain, Water and Thunder a shortest sequence has ten steps. Both words have identical 64-by-64 actions.

The word fixes the 36-dimensional symmetric space and acts like simultaneous trigram scaling on the skew space. It cycles the seven normal labels and yields four orbits of seven channels. In [Proof 35](../../../proofs/hadamard-gravity/) coordinates the corresponding scaling advances by 15 modulo 21. A full one-place shift on the projective labels fails to commute with trigram exchange. The proof's serial routing premise remains open.

## How to reproduce the balanced read

For each of the seven powers of the scaling word, apply each of the eight possible final orientation gates to the same prepared input. This gives the affine maps $x\mapsto\beta^{-j}x+u$. In the schedule, column input_i_to contains the output ID for input channel i. Every one of the 784 input-output combinations occurs twice. The independent check in test 27 uses the full 64-record matrices without reading the endpoint schedule.

One visit per combination would send the three sides of a triangle into a fixed seven-edge star 21 times in total. Each permutation contributes zero or two visits, making this impossible. The lower bound concerns equally weighted configurations that work for every input. It does not count individual Walsh sweeps or constrain arbitrary mixers.

The uniform power distribution attains the quadratic minimum of [Proof 36](../../../proofs/frobenius-closure-cost/) if these powers are used as normalized shares. The detector can retain off-diagonal correlations. Establishing that the field chooses these settings and identifying the shares with phase increments remain open. The algebra supplies no electromagnetic or gravitational scale.

## Run locally

Keep the sibling studies together. Use Python 3.10 or later with NumPy and SymPy. The last two commands require pdfLaTeX with TikZ and Latin Modern.

    python3 -B routes.py > results.txt
    python3 -B -m unittest -v > checks.txt 2>&1
    python3 -B plot.py
    pdflatex -halt-on-error study.tex
    pdflatex -halt-on-error study.tex
