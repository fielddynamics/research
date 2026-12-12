# Removing alpha cores before the isobar comparison

The [walk and shell counting follow-up](SIERPINSKI_COUNTS.md) derives the original landmark score and checks what changes when the proton and neutron pair counts are retained separately.

**Outcome.** Removing all possible $2p+2n$ groups raises the predicted Te-132 minus Sn-132 binding difference from 0.150333 to 0.207602 MeV. This reaches the largest possible positive contrast for any shared ordering of the proposed sequential excess walk. AME2020 gives 7.076949 MeV. The post-alpha rule also raises the mean absolute error over all 12,262 measured same-mass pairs. The more informative test is to hold the excess counts at 32 and 28 while adding an alpha-sized group to each isobar.

![Binding differences and local offsets for the 21 pairs with excesses 32 and 28](alpha-isobars.png)

## Pure isobar differences

For each pair with equal $A$ and $Z_j>Z_i$, compare $B_j-B_i$ to $h_j-h_i$. A mass-only term $g(A)$ cancels. Each distinct unordered pair receives equal weight. Pairs sharing nuclei are correlated. The errors below are descriptive. There is no training or empirical scale selection.

Use the [original scale and projector](README.md) with
$h=D A\|P_{21}b\|^2$ and $D=(\sqrt5-2)17^2/(2\cdot13\cdot192\cdot21)$. As in the source note's numerical example the dimensionless result is read in MeV. This convention leaves the physical energy normalization open. The sign of the entire ledger is immaterial.

* **Flat** fills neutron and proton prefixes separately modulo 64, then subtracts them.
* **Post-alpha** removes $m=\lfloor\min(Z,N)/2\rfloor$ groups, then writes $|N-Z|$ majority entries from address zero. An odd minority count leaves one additional neutron and one proton. Append a majority entry and a minority entry in distinct slots, neutron positive and proton negative, using neutron first on a tie. This retains all $A-4m$ remaining particles and total signed count $N-Z$. All tested residuals fit one ledger.
* **Post-alpha, finer grades** keeps exactly the same entries and explicitly removes the grade-one mode so that every aligned completed 16-block disappears.
* **Zero** predicts equal binding within each mass. This is the reference for any pure bulk envelope.

| Rule | All binding pairs MAE | Adjacent $Z$ MAE | Even-even step of two MAE | Two-neutron gap pairs MAE |
|---|---:|---:|---:|---:|
| Number of pairs | 12,262 | 2,249 | 530 | 1,048 |
| Zero | 13.938443 | 5.377181 | 9.807817 | 0.856012 |
| Flat | 13.888771 | 5.361588 | 9.777294 | 0.874656 |
| Post-alpha | 13.997137 | 5.385879 | 9.809595 | 0.880818 |
| Post-alpha, finer grades | 13.938784 | 5.384779 | 9.806044 | 0.868902 |

All errors are in MeV. The gap comparison uses $\Delta_{2n}=2B(Z,N)-B(Z,N-2)-B(Z,N+2)$ at 551 eligible even-even centers and differences it at fixed $A$. It also eliminates $g$. For Sn minus Te the measured gap contrast is +6.037450 MeV. Flat gives −0.226692 and post-alpha gives −0.115624 MeV.

Reversing the last two entries, using overlapping residual prefixes or canceling the odd pair gives binding MAEs of 13.994530, 13.993720 and 13.994145 MeV. These choices agree on every even-even example. On the 2,081-nuclide Proof 28 sample alone, the 10,734 binding pairs give 14.385281 MeV flat and 14.489459 MeV post-alpha. These pair errors differ from the median-based floors reported in Proof 28.

The alpha count is a bookkeeping hypothesis. A zero residual for He-4, C-12, O-16, Ne-20 and Ca-40 follows immediately. The original signed flat rule also gives zero at $Z=N$. This test cannot establish the presence of spatially distinct alpha particles, magicity or stability.

## Which grades actually close?

The [separate grade tests](THREE_SWEEPS.md) extend these examples to all even-even gaps in the Proof 28 sample and compare rotational filling orders.

[Proof 26, Theorem 6](../../proofs/recursive-field-closure-response/PROOF_26.md) cancels frequencies **with a nonzero suffix** on completed prefix blocks. An aligned 16-block is uniform internally while its contrast with the other three blocks survives. For the first $d$ filled addresses the exact squared projection norms are

| $d$ | Grade 1 | Grade 2 | Grade 3 |
|---:|---:|---:|---:|
| 4 | 3/4 | 3 | 0 |
| 16 | 12 | 0 | 0 |
| 28 | 27/4 | 1 | 0 |
| 32 | 16/3 | 0 | 0 |
| 64 | 0 | 0 | 0 |

Sn-132 has 25 groups and 32 excess neutrons. Te-132 has 26 groups and 28 excess neutrons. Only Te has a grade-two contribution. Its value alone gives +0.085904 MeV after removing grade one.

Across all 2,548 nuclides, the ratio of summed grade-one squared norms to summed total projected squared norms is 59.78% flat and 79.47% post-alpha. This statistic gives a different result from the suggested 85–90%. No separate Check 1 implementation was available. The raw square $(c_1^\top b)^2$ is 192 times the normalized grade-one projection. Substituting the raw square gives a post-alpha pair prediction RMS 3.48 times the AME pair RMS and a binding MAE of 55.293 MeV. The correctly normalized full post-alpha prediction RMS is only 1.76% of the AME pair RMS.

## Sharp bound for every common ordering

Write $m_d$ for the number of three-address rotation orbits with both filled and vacant entries in a binary prefix of length $d$. Averaging a mixed orbit loses exactly $2/3$ of squared norm. The singleton loses nothing. Removing the mean therefore gives

$$
F_d=\|P_{21}b_d\|^2=d-d^2/64-2m_d/3.
$$

Extending a prefix from 28 to 32 flips four entries, so $|m_{32}-m_{28}|\le4$. Consequently

$$
F_{28}-F_{32}=-1/4+2(m_{32}-m_{28})/3\le29/12.
$$

The table attains equality. Multiplying by $132D$ gives **0.207602096 MeV**. This is a sharp ceiling for nested binary prefixes with the same address order and the stated coefficient. Allowing the core count to change the order, physical coupling or address weights changes the hypothesis.

## What adding two protons and two neutrons measures

Write $B_d(A)$ for the binding at excess $d=N-Z$, and define $R(A)=B_{28}(A)-B_{32}(A)$. There are 21 even-even pairs from $A=128$ to $208$ in steps of four. The proposed model predicts $R(A)=DA(F_{28}-F_{32})$. This has fixed sign for any one shared walk. AME2020 gives +0.165671 MeV at 160 and −1.589770 MeV at 164.

Consider the local combination

$$
L(A)=R(A)-\frac{R(A-4)+R(A+4)}{2}.
$$

Every law $B_d(A)=g(A)+A f(d)+j(d)$ predicts $L=0$ identically for arbitrary functions $g,f,j$. This includes any constant rescaling of the excess projection. The three measured contrasts at 128, 132 and 136 are 14.558491, 7.076949 and 10.439197 MeV. They give **$L(132)=-5.421895$ MeV**, the largest absolute offset among the 19 interior masses.

This is equivalent to an alpha-separation test. With $S_\alpha(A,d)=B_d(A)-B_d(A-4)-B({}^4\mathrm{He})$,

$$
2L(A)=[S_\alpha(A,28)-S_\alpha(A+4,28)]
      -[S_\alpha(A,32)-S_\alpha(A+4,32)].
$$

The alpha binding cancels exactly. The six measured nuclei therefore test how the energy of adding a $2p+2n$ group depends on the existing nucleus. The result alone cannot isolate the physical cause of the offset.

### An independent smooth control

The [repository liquid-drop coefficients](../matter/gfd_bethe_weizsacker_energy_binding/gfd_bethe_weizsacker.py) give $a_a=21+13/4-1=23.25$ and $a_c=0.0304a_a$. For even-even partners the pairing, volume and surface terms cancel at fixed $A$. The surviving Coulomb and asymmetry terms give

$$
R_{\rm BW}(A)=23.25\left[\frac{240}{A}-0.0304\frac{2A-62}{A^{1/3}}\right].
$$

This changes sign at $A\simeq163.19$ and reproduces the sign in all 21 pairs. It gives $R_{\rm BW}(132)=14.231957$ MeV and $L_{\rm BW}(132)=-0.044351$ MeV. The local discrepancy remains −5.377544 MeV. Adding the post-alpha correction leaves this local discrepancy unchanged and increases the MAE on the 530 even-even step-two pairs from 1.952150 to 2.006023 MeV. A useful follow-up should retain separate proton and neutron shell information and test this local combination across the full chain.

## Reproduction and data

Run from the repository root with NumPy, SciPy, SymPy and Matplotlib. Omit the figure argument to skip Matplotlib.

~~~sh
cd research/isobar-contrast
OPENBLAS_NUM_THREADS=1 python verify_alpha_isobars.py --json alpha-isobars.json --figure alpha-isobars.png
~~~

The [results file](alpha-isobars.json) includes both samples, pair counts, MAE, RMS, prediction-to-data RMS ratios, median floors, all odd-pair variants and all 21 repeated comparisons. The additional liquid-drop rows retain either the repository pairing of $\pm12$ MeV or the previously tested $\pm12/\sqrt A$ variant, with zero pairing at odd mass. No coefficient was refitted.

The 2,081 [Proof 28 records](../../proofs/isobar-error-floor/data/SOURCES.md) plus [467 additional records](ame2020-extra.csv) reproduce the 2,548 AME2020 records with $A>1$ in the normalized mass-excess table documented there. Its SHA-256 was checked against the published repository value before extracting the extra rows. The neutron and hydrogen reference rows enter only through the Proof 28 mass constants. The verifier checks the two input hashes. [AME2020 mass evaluation](https://doi.org/10.1088/1674-1137/abddaf) · [IAEA table](https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt)
