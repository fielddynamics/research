# 06 · Choosing a route through 21 Walsh directions

Read the [three-page illustrated note](routing.pdf). This study asks which extra assumptions would pick the Singer route used in [Proof 35](../../../proofs/hadamard-gravity/), Lemma 2. Theorems 1 and 3 motivate two separate tests. Does the signal visit every gain? Can a detector measuring four at a time recover all 21 intensities?

## [T] Selection in a specified family

The definition of a direction is Proof 35's simultaneous scalar orbit on nonzero Walsh frequency labels. Write $\omega^2=\omega+1$ and encode $0,1,\omega,\omega^2$ as 0,1,2,3. Every recorded point has last nonzero coordinate 1. The field trace of an element is its high bit in this encoding. The tests check the Walsh pullback identity on every address and every frequency.

We stipulate an additive bijection of triples that carries each direction into a direction. Its rule on $\omega v$ must be either $\omega A(v)$ or $\omega^2 A(v)$ for nonzero $v$. Comparing $v,w,v+w$ with independent images forces the same choice for both. For dependent images use a third independent image. Consequently the two classes in the census exhaust these bijections. The preserving class is linear over the field. The reversing class is a linear map after coordinate squaring.

The flag sends $b=c$ to $c'=0$ and $a=b=c$ to $b'=c'=0$, in both directions. The interchange rule sends the input swap of slots 1 and 2 to the output swap of slots 2 and 3. The advance sends the first axis to the second. Letter 3's lower-index interchange motivates comparing slots. Transporting that comparison and advancing an axis are **added assumptions**.

| Preserving maps up to common scale | All | No fixed direction | Single circuit |
|---|---:|---:|---:|
| Flag | 576 | 240 | 144 |
| Flag and advance | 144 | 60 | 36 |
| Flag and interchange | 12 | 5 | 4 |
| All three | 3 | 2 | 2 |

The two surviving maps are $L_k(a,b,c)=(kc,a+c,b+c)$ for $k=\omega,\omega^2$. Both have the middle positions 1, 4, 14, 16. Dropping interchange permits $(\omega c,\omega(a+c),b+c)$, a 21-cycle with positions 1, 6, 8, 18. Dropping advance permits $(a+b+c,a+c,b+c)$ with three circuits of seven. Thus the selection is conditional even inside the field geometry.

## [T] A reflected update has a different return

Conjugating $L_\omega$ by coordinate Frobenius $J$ gives $L_{\omega^2}$. Inserting $J$ at every step gives $R_k=L_k J$ instead. Coordinate squaring on these labels is distinct from either a swap of two field slots or a spatial exchange of TetA and TetB. See [study 01](../frobenius-closure/).

Here is an independently checkable certificate for $R_\omega$. Apply the update, then divide by the last nonzero coordinate. Each row wraps around to its first entry.

    100 010 001 211 110 011 210 031 321 121 101 201 221 111
    310 021 131 301 231 331 311

Swapping digits 2 and 3 gives the other reflected route. The second row starts at its selected point here. The CSV starts it one position later. This seven-point set is fixed by $R_\omega^7$ and meets seven ambient lines in triples and fourteen in singletons. It differs from the plane fixed by $J$.

With diagonal gains, after 21 steps a short-loop signal has multiplied the seven gains three times. A long-loop signal lands seven positions away after traversing its loop once and another half. Unit gains conceal this failure if the instrument reads total power alone.

## [T] Reconstruction with sums only

Read 14 shifts of the original four-point group on the line $c=0$. Then put back $[1,0,0]$ and remove $[k^2,1,0]$, the one selected point on the short loop. Read seven shifts of that group. This is the unique working choice among the five possible omissions on that line for the specified schedule. It assumes the orientation and $k$ are known and that the detector can change its mask. It needs no single-direction intensity measurements.

| Test | Exact result |
|---|---:|
| Original preserving route, absolute scan determinant | 76,832 |
| Reflected route, independent original sums | 14 |
| Reflected route, absolute determinant after changing the mask | 928 |
| Alternative omissions on the line, independent sums | 14 or 20 |

The note gives the seven invisible perturbations and the minimality argument. The signed difference matrix in that argument has entries $J_{ij}=\sum_{d\in\{1,4,6\},\,i+d\equiv j\bmod 7}(-1)^{\lfloor(i+d)/7\rfloor}$ with indices starting at zero. Its absolute determinant is 29. The repaired detector on the invisible space has absolute determinant 32. In the last test the two inverses reconstruct every basis input, hence every intensity vector by linearity. The Fano line comes from the complement $\{2,3,5\}$ of the repaired residues, distinct from the original triple $\{1,4,6\}$.

**Scope [E].** These tests do not identify a physical router, establish a chiral drive, normalize the gains to the electromagnetic coupling or select the source ratio. No value of measured gravity enters. The diagrams represent routing of frequency labels. Proof 35 stays unchanged.

## Reproduce

Run with Python 3.10 or newer and SymPy from this directory.

    python3 -B routing.py
    python3 -B -m unittest -v

The first command writes census.csv and orbits.csv and prints the summary saved in results.txt. Read the three-digit CSV labels as strings to preserve leading zeros. The second runs 28 exact checks recorded in checks.txt. To rebuild the note, run pdflatex routing.tex twice. In the standalone download, relative links to the research repository apply only inside the full tree.
