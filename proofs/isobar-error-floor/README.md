# Proof 28 · Isobar error floors for mass-only nuclear binding

**[T] Exact theorem.** A total binding law of the form \(B(Z,N)=g(Z+N)\) gives every isobar the same binding prediction. On any finite labeled sample, its sharp mean absolute, root mean square, and worst-case errors are determined by the spread within each isobar group. The same result applies to two-neutron separation gaps. Those predictions are also identical across each fixed mass number.

[Proof and derivation (PDF)](GFD-Proof-28.pdf) · [LaTeX source](proof.tex) · [Data and provenance](data/SOURCES.md)

## AME2020 application [O]

| Observable and sample | Points | Distinct \(A\) | MAE floor (MeV) | RMS floor (MeV) | Worst-case floor (MeV) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Total binding, common model coverage through \(A=208\) | 2,081 | 193 | 9.640 | 12.433 | 33.009 |
| Total binding, Paper XIII overlap | 75 | 73 | 0.056 | 0.247 | 1.233 |
| Two-neutron gaps, all eligible even-even centers | 456 | 95 | 0.513 | 1.146 | 5.234 |
| Two-neutron gaps, same-\(A\) groups containing magic and nonmagic neutron counts | 156 | 33 | 0.975 | 1.637 | 4.072 |

In the broad mass sample, 192 mass numbers have multiple nuclides. In the Paper XIII overlap, two do. Dividing each absolute binding error by its mass number before averaging gives a broad-sample floor of 104.511 keV per nucleon.

Tin-132 and tellurium-132 give evaluated two-neutron gaps of 6.527132 MeV and 0.489682 MeV. Their difference of **6.037450 MeV** is a calibration-independent target for an isotope-sensitive correction. A common prediction has an error of at least **3.018725 MeV** on one of the pair. [AME2020 evaluation](https://doi.org/10.1088/1674-1137/abddaf)

## Implication for the GFD binding model

The bulk envelope in Paper XIII depends on \(A\) alone. Its calibration and shape can change the common value at each \(A\), while the measured isobar contrast remains. In a decomposition \(B=g(A)+h(Z,N)\), the within-isobar part of \(h\) is where isotope-resolved binding enters. The proof gives its exact squared-error target and the required neutron-gap contrast. Deriving an isotope- and state-sensitive correction from GFD geometry remains an open research problem. [Paper XIII](../../papers/13-nuclear-binding-bidirectional-sst/)

## Reproduction

From the repository root, run

~~~sh
python proofs/isobar-error-floor/verify_isobar_error_floor.py
~~~

The verifier runs **33 checks** with the bundled input and Python's standard library. It uses rational arithmetic through the conversion to report precision, with a floating-point square root for displayed RMS values. To rebuild the PDF, run `latexmk -pdf proof.tex` in this directory. The build output is `proof.pdf`.
