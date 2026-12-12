# Test 44 · Which oxygen gap could measure screening?

**Completed · AME2020 comparison and algebraic inverse**
[Task](TASK.md) · [Numerical summary](results.json) · [Drives](drives.csv) · [Transfer controls](transfer.csv) · [Figure](../test-46-quartet-modes/oxygen-modes.pdf)

## Hypothesis and method

If every helium contributes the same dimensionless difference between the exterior and bound responses at unit drive, multiplying that difference by four helium binding energies should give the oxygen gain. Test this against the [AME2020 atomic masses](../data/SOURCES.md). Use $Q_n=nM_\alpha-M_{n\alpha}$ in energy units, so positive values indicate gain relative to separate helium atoms. The mass-number terms cancel. The Be-8 reference is an unbound resonance. These are threshold comparisons and impose no formation history.

## Observations

The lab's atomic convention gives $B_\alpha=28.295662378$ MeV. Four copies give 113.182649512 MeV and oxygen has 127.619315162 MeV. The difference **14.436665650 MeV** is 12.755193% of the input binding or 11.312289% of the final binding. Those denominators answer different questions.

With odds $r\ge0$ and drive $x=r+r^2$, subtract the two screening functions at the same drive.

$$g(r)=\frac{x}{1+x}-\frac r{1+r}=\frac{r^2}{(1+r)(1+r+r^2)},\qquad
g'(r)=\frac{r(2+2r-r^3)}{[(1+r)(1+r+r^2)]^2}.$$

The cubic factor has one positive root. The difference increases from zero to 0.191602586 at $x=4.899688$, then decreases to zero. At $x=1$ it is exactly $(\sqrt5-2)/2=0.118033989$. The energy conversion $Q_n=nB_\alpha g$ is an extra assumption from the [four-cell study](https://github.com/fielddynamics/research/blob/main/research/isobar-contrast/TETRAHEDRAL_DRIVE.md).

| Inventory | Observed gain (MeV) | Unit drive (MeV) | Effective drives inferred from gain |
|---|---:|---:|---|
| Be-8 | −0.09184026 | 6.679700 | None |
| C-12 | 7.27474761 | 10.019550 | 0.662807 or 98.668469 |
| O-16 | 14.43666565 | 13.359400 | 1.128919 or 35.014307 |

Attenuating the oxygen unit-drive term only increases its **1.077266 MeV deficit**. Picking a drive to solve each threshold separately loses predictivity. Even an exact inversion would leave two branches for oxygen.

## The smaller gap cancels every fixed pair contribution

The carbon gain is 7.27474761 MeV. Adding a helium to carbon gives $Q_4-Q_3=7.16191804$ MeV. Their difference is

$$D=2Q_3-Q_4=M_{16}+2M_4-2M_{12}=112.829570\ \mathrm{keV}.$$

For any constant link energy $u$, $2(Q_3-3u)-(Q_4-6u)=D$. Thus $D$ cannot identify a common shift per link. Using the Be-8 value for $u$ leaves 7.55026839 MeV and 14.98770721 MeV respectively. The small difference coexists with large failures of pair additivity. Changes of state, Coulomb energies and collective effects can all contribute.

The ratio $D/Q_3=1.550976\%$ is close to $1/64=1.5625\%$. This observation motivated testing $Q_4^{\rm trial}=(127/64)Q_3$. It uses measured carbon and was selected after inspecting oxygen. The trial gives **14.435827289 MeV**, low by **838.361 eV**. For coefficients $(3t-4,-t,1)$ on the three atomic masses with $t=127/64$, the triangle inequality bounds the standard deviation by $\sum_i|c_i|\sigma_i=0.593$ eV even allowing unknown correlations. That bound concerns tabulated marginal uncertainties only.

Changing to nuclear masses gives $Q_n^{\rm nuc}=Q_n+nE_e(2)-E_e(2n)$ for positive total electron binding $E_e$. As a sensitivity check the approximate expression $(14.4381Z^{2.39}+1.55468\times10^{-6}Z^{5.35})$ eV leaves the trial about 686 eV low. This empirical correction is too crude for precision inference at low $Z$.

## Transfer and summary

Across 158 available triples of inventories $(Z,N),3(Z,N),4(Z,N)$, 100 have $Q_3>0$. Only helium among those 100 gives $0\le D\le Q_3/64$. Although the correction moves all 100 closer than $2Q_3$, it overshoots the needed correction for helium and is too small for every other positive case. For O-16 → Cr-48 → Ge-64 the trial is high by 21.406 MeV. These overlapping combinations include unstable species and provide context, without constituting a significance test. The results do not justify applying the fraction recursively.

A static binding difference cannot identify a frequency-dependent impedance. [Test 45](../test-45-hexagram-return/) asks which signals have an actual $1/64$ power return, and [Test 46](../test-46-quartet-modes/) tests whether the proposed occupancies excite them.

## Reproduction

Run **python test-44-oxygen-screening/verify_screening.py** from the lab root. The [verifier](verify_screening.py) uses rational mass differences, symbolic differentiation and bracketed roots. The transfer table uses MeV throughout.
