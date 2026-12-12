# What survives the first pair after closure?

[Figure PDF](shell-fill.pdf) · [Python](verify_shell_fill.py) · [Results](shell-fill.json) · [2,548 masses](fill-masses.csv) · [3,578 differences](fill-differences.csv) · [Baseline](../test-02-shared-gates/ANALYSIS.md)

**Result.** Retaining the occupied fraction of each open shell improves the two-neutron and two-proton gap errors in all four parity samples. An added shared response improves same-mass differences, but it misses an asymmetry around tin-132. The correction also works on a conventional liquid-drop baseline. This comparison supports the importance of shell boundaries without identifying a unique microscopic origin.

![Shell penalties, width permutations and the two approaches to tin](shell-fill.png)

## 1. Which information went missing?

In the [previous calculation](../test-02-shared-gates/ANALYSIS.md) we projected the circular edge drive into the kernel of the unsigned incidence matrix. Consider the first cell after a complete quartet. It brings one higher-level bridge, whose drive is zero. At each earlier vertex the three internal drive phases sum to zero. The old drive remains in the kernel, so even the rejected component of the drive is zero before and after this addition. The input that changed is **vertex occupation**.

As a first check, retain the prefix occupation $f_p$ of $p$ proton pairs on 64 addresses, and similarly $f_q$ for neutrons. Complete ledgers have zero contrast. Apply the [three-sweep](../../../isobar-contrast/THREE_SWEEPS.md) rotation average $Q=(I+R+R^2)/3$ and subtract the all-entry average to obtain $K=Q-\mathbf1\mathbf1^T/64$. The simultaneous digit rotation fixes zero and cycles the other three values. The trial binding contribution is $C f_p^T K f_q$, where $C=17m_ec^2/4=2.17174554$ MeV is the earlier trial scale. Each mixed difference selects a single kernel entry times $C/4$. The change in the two-neutron gap on adding one proton pair is exactly

$$C(K_{p-1,q-1}-K_{p-1,q}),$$

with indices taken modulo 64. Of 426 gap changes avoiding equal inventories, only 34 receive a contribution. The mean absolute error (MAE) rises from 0.2921 to 0.3248 MeV. At tin, $p=25,q=41$, the two selected entries agree. Retaining a vertex label is insufficient with this particular interaction.

## 2. Measure the open shell instead

Use the inherited [shell endpoints](../../../isobar-contrast/SIERPINSKI_COUNTS.md) in pair units,

$$P_j=\binom{j+2}{3}-\mathbf1_{j\ge4}\binom j2=(0,1,4,10,14,25,41,63,92).$$

The endpoint at 92 pairs is an extrapolation. For a shell of $L$ slots holding $k$ pairs, let $b$ be its binary occupancy vector. The squared norm after removing the mean is

$$U(k,L)=\|b-(k/L)\mathbf1\|^2=k-k^2/L=k(L-k)/L.$$

This follows from $b^Tb=k$ and $\mathbf1^Tb=k$. It is unchanged by permutations of occupied sites, or by exchanging particles and holes. It vanishes on both boundaries and is $1-1/L$ on the first step. It therefore distinguishes the previously invisible first pair whenever $L>1$. It cannot encode the order in which individual sites filled.

Let $u,v$ denote the two species' values of $U$. Take the preceding smooth-plus-contact hybrid as $B_h$. The trial $B_s=B_h-C(u+v)$ uses a **postulated** penalty. Neither its sign nor its conversion to MeV is proved. For an odd count we average the corrections at adjacent integer pair counts, independently for both species. The baseline remains at the actual $(Z,N)$.

**Exact gap formula.** Define $D_nB=2B(Z,N)-B(Z,N-2)-B(Z,N+2)$, with $D_p$ defined by exchanging the roles. For even count in the varying species, applying this operator to the quadratic penalty gives

$$D(B_s-B_h)=
\begin{cases}
-2C/L & \text{inside one shell},\\
C(2-1/L_- -1/L_+) & \text{at a boundary}.
\end{cases}$$

The second line follows by evaluating the two neighbors, one hole below and one particle above. Tin-132 has neutron widths 16 and 22. The formula adds 4.109 MeV to 0.717, giving 4.826 against 6.527 MeV. This correction is separable, so every fixed-neutron change in the gap with proton number remains exactly as before.

## 3. A shared variable and a constraint from tin

Consider one compensating coordinate $x$. Completing the square gives

$$H(u,v)=\min_x\{ux^2+v(1-x)^2\}=\frac{uv}{u+v},\qquad H(0,0)=0.$$

The minimum is at $x=v/(u+v)$ for positive total load. Test $B_c=B_s+CH(u,v)$. The use of this minimum as a binding gain is an additional assumption. This response changes 415 of 426 gap changes away from equal counts. Their MAE goes from 0.2921 to 0.2881 MeV. Over all 474 changes, MAE worsens from 0.5158 to 0.5253 MeV. On 530 even-even isobar steps the MAE improves from 1.9414 to 1.6623 MeV. For the 526 mixed differences it improves from 0.1604 to 0.1563 MeV.

**A local impossibility result.** Hold $N=82$ and compare the neutron gap at tin with the gaps at cadmium and tellurium. Subtract the corresponding changes already predicted by $B_h$. For any extra interaction $J(u,v)$ that vanishes on the axes, the extra height of the tin gap above either neighbor is $J(u,v_-)+J(u,v_+)$, where $v_-=15/16$ and $v_+=21/22$. The proton loads are $u_{\rm Cd}=10/11$ and $u_{\rm Te}=15/16$. Therefore every such interaction nondecreasing in $u$ requires the tellurium side to be at least as large.

| Extra height at tin (MeV) | Relative to Cd-130 | Relative to Te-134 |
|---|---:|---:|
| Required by AME2020 after subtracting the baseline | 1.961779 | 1.105535 |
| Shared response | 2.013578 | 2.045183 |

The required ordering is reversed. If the fitted heights were $a\le b$ and the targets were $l>r$, the sum of absolute errors would be at least $l-r$. Hence the two-side MAE is bounded below by **0.42812 MeV** for this class at this fixed baseline. The result also permits adding any separable correction. It does not cover a different bulk curve or an interaction that treats particle and hole states separately.

## 4. Benchmark and controls

Each observation has equal weight. All gap values below are MAEs in MeV. The previous and liquid-drop baselines both include the earlier even-even equal-count bonus. The shell penalty uses the same coefficient in both models.

| Varying species and fixed spectator | Cases | Previous | Shell | Shared | Liquid drop | Liquid drop + shell |
|---|---:|---:|---:|---:|---:|---:|
| Neutrons, even Z | 551 | 0.749 | 0.582 | 0.656 | 0.755 | 0.563 |
| Neutrons, odd Z | 522 | 0.738 | 0.546 | 0.630 | 0.744 | 0.529 |
| Protons, even N | 502 | 1.030 | 0.875 | 0.919 | 1.045 | 0.861 |
| Protons, odd N | 473 | 1.026 | 0.870 | 0.906 | 1.045 | 0.864 |

For 456 matched even-even neutron gaps the shell model gives 0.481 MeV against 0.676 previously, 0.472 for liquid drop plus shell, 0.419 for FRDM2012 and 0.412 for HFB-14. For 418 matched proton gaps the corresponding values are 0.734, 0.912, 0.730, 0.506 and 0.470. All members of each matched triplet are within $4\le A\le208$ and in both reference tables. The aggregate improvement has exceptions. At 51 conventional magic proton centers with even neutron count, the shell term worsens MAE from 2.200 to 2.459 MeV, while the shared trial gives 1.696.

**Boundary controls.** Exclude every triplet touching $N=Z$. Permute the widths 4, 11, 16, 22 between pair counts 10 and 63, leaving the outer endpoints fixed. The inherited sequence is uniquely first in all four samples. The controls include the ungated tetrahedral sequence, a repeating four-pair shell, and moving the internal endpoints after the first by one pair. No coefficient was refitted.

| Gap sample | Cases | Inherited | Next best order | Ungated | Four-pair shells | No shell term |
|---|---:|---:|---:|---:|---:|---:|
| Neutrons, even Z | 502 | 0.396 | 0.462 | 0.723 | 1.766 | 0.592 |
| Neutrons, odd Z | 522 | 0.546 | 0.624 | 0.862 | 1.819 | 0.738 |
| Protons, even N | 456 | 0.706 | 0.753 | 0.973 | 1.892 | 0.884 |
| Protons, odd N | 473 | 0.870 | 0.900 | 1.103 | 1.911 | 1.026 |

The inherited endpoints already encode known magic numbers. These overlapping comparisons on AME2020 are exploratory sensitivity checks, with no blind holdout, significance test or propagation of mass uncertainties.

**Absolute binding depends on the reference.** Across 2,548 nuclides, adding the shell penalty raises MAE from 161.50 to 193.94 keV per nucleon. To preserve the previous prediction at zinc-64 add the same $C(10/11+24/11)$ MeV to every total binding. This changes MAE to 150.87 keV per nucleon and mean absolute percentage error to 2.534%, compared with 2.700% previously. The offset alone gives 163.10 keV per nucleon. This reference choice preserves a model value, without imposing the measured zinc mass. All differences in this report cancel any constant offset. We have no independent derivation of the absolute reference.

## Reproduction

Run **python verify_shell_fill.py --plot** in this folder using NumPy and Matplotlib. The script checks the [source tables](../data/SOURCES.md), the earlier hybrid masses, the projection identities, the analytic gap formulas and the two-sided bound. The output labels **n_even**, **n_odd**, **p_even** and **p_odd** specify the varying species and the parity of the fixed species. **change** is $D_n(Z,N)-D_n(Z-2,N)$, **isobar** is $B(Z,N)-B(Z-2,N+2)$, and **mixed** uses the quarter-scaled difference from the [prior analysis](../test-02-shared-gates/ANALYSIS.md). Blank cells indicate unavailable reference predictions or an address calculation confined to even-even nuclei.
