# Do all three sectors equalize projective transmission?

**The four odd gates receive a different share of transmitted power from the share required by 17/13.** The ratio varies with time, including after averaging over both rotating sectors. Repeatedly filtering and re-inserting the field also fails to equalize the transmissions.

## Extending the gate test

Use the resolved periodic pair of [Study 27](TRANSMISSION27.md), unit coupling, all four ports, zero crystal momentum, in the vacuum linearization. Compare its original 3+1 Origin with the [six-axis corner](CORE31.md) core on both cells. The linearization is also the small-signal limit of the contact dynamics about zero. This test does not measure nonlinear scattering off a prepared vortex.

For each projective normal q, the binary Walsh characters Wⱼ(x) = (−1)^Tr(ωʲ q·x) give three columns. The same Walsh table comes from the Chinese Pascal subset identity checked in [singer27.py](singer27.py). Take their discrete three-point transform

    Fₘ(q) = (W₀ + ζ⁻ᵐ W₁ + ζ⁻²ᵐ W₂) / √192,    ζ = exp(2πi/3).

The invariant columns F₀ are the 21 centered gates of [the sixfold test](CYCLE34.md). For m = ±1 the columns obey Fₘ(Rx) = ζᵐ Fₘ(x). Thus all three 21-column sets have the same projective labels. Changing a representative of q only changes the column phase. Together with the uniform column 1/8 these give an orthonormal 64-dimensional frame. All modes, including the uniform one, evolve in the physical propagator. We exclude the uniform column from the 21-label input and output accounting.

For the chamber transfer from B₀ to A₁, form the 63 × 63 contrast matrix K in this frame. Its off-sector blocks vanish by symmetry. At time one the two rotating blocks are transposes of one another, as required by reciprocity. For each input label q, measure the sum of squared output amplitudes over the 63 contrasts. The combined test averages these powers equally over the three sectors before taking a ratio. It is an incoherent input ensemble.

Let I be total transmitted weight from the four odd binary labels and O the weight from the other seventeen. The tested ratio O/(O−I) equals 17/13 exactly when I/(O+I) = 4/21. This is weaker than requiring all labels to transmit equally.

## A short-time obstruction

Write Z = 36 H[A₁,B₀], an integer matrix shared by both models. Each output amplitude begins at order t with coefficient proportional to F† Z F. Before normalization the rotating frames are A + ζB and its conjugate for integer A = W₀ − W₁ and B = W₂ − W₁. Taking squared magnitudes by |a+ζb|² = a² − ab + b² gives exact leading power ratios.

| Input ensemble | Leading ratio |
|---|---:|
| Invariant contrasts | 331/235 |
| Each rotating sector | 23/11 |
| Equal mixture | 233/137 |

The first result independently reproduces the gate check. The mixed fraction is a ratio of integer sums for this geometry and weighting. There is no identification of either integer with an external physical constant. These results exclude a time-independent identity of 17/13 under this test.

## Free evolution compared with repeated reads

All rows below combine the three sectors. At integer n the uninterrupted run evolves the full Hamiltonian for n time units. In the second protocol an external controller takes only the 63 output contrasts after each unit, places them in the input chamber with unchanged coefficients, and clears all other coordinates. Its transfer is K(1)ⁿ. We do not renormalize. This is a repeated transmission control, not an autonomous recursive law.

| Core | n | Free ratio | Reinserted ratio | Free mean power | Reinserted mean power |
|---|---:|---:|---:|---:|---:|
| Original | 1 | 1.298198 | 1.298198 | .024684 | .024684 |
| Original | 4 | 1.365264 | 1.153144 | .133546 | 6.047 × 10⁻⁶ |
| Original | 21 | 1.222998 | 1.000062 | .259612 | 3.139 × 10⁻²⁴ |
| Corner | 1 | 1.272095 | 1.272095 | .023830 | .023830 |
| Corner | 4 | 1.375165 | 1.034337 | .124161 | 1.548 × 10⁻⁵ |
| Corner | 21 | 1.257509 | 1.000000001 | .240134 | 7.727 × 10⁻²² |

The ratio approaching one in this table indicates that relatively little surviving weight comes from the four odd labels. Equal transmission would give about 1.307692. The numerical continuous-time mean of free **powers**, formed by summing squared amplitudes of distinct spectral projectors before taking the ratio, gives 1.285984 original and 1.296180 corner. The coefficients of variation across the 21 averaged label powers remain 6.40% and 7.03%. Eigenvalue grouping tolerances 10⁻¹⁰ and 10⁻⁸ give the same clusters and results.

## The separate product test

The [Study 28](DET28.md) volume read is the squared determinant of one 21-dimensional transfer block. At time one in the corner model we get 1.868 × 10⁻⁶³ for the invariant block and 4.869 × 10⁻⁷¹ for each rotating block. The comparison value α²¹ is 1.338 × 10⁻⁴⁵ using 1/137.035999177. The squared determinant, measured mean power, and read-and-reinsert power are different observables. None of these tests derives the Paper 07 coefficient or the choice of the determinant as a physical source. A match at an adjustable sampling time would require an independent reason for that time.

Run `OPENBLAS_NUM_THREADS=1 python -B weights34.py` to emit the full JSON. Tests check the Walsh basis, exact leading fractions, independent numeric onset, sector isolation, transpose pairing, degenerate eigenspaces, and agreement of full propagator powering with direct evolution through time 21.
