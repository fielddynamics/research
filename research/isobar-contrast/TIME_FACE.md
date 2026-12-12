# Does three-face balance predict escape above 192?

**Research result.** The directional outlet in Stage VIII responds to the mismatch between the four complex amplitudes. The shared Origin responds to their sum. These two readings of “throat” give opposite selections. The sector count alone specifies neither the amplitudes nor the outlet. In the heavy isotope chains with coverage, the strongest increase in alpha-decay energy follows neutron number 126 across five different masses.

![Phase-dependent fraction and even-even alpha-energy changes](time-face.png)

[Python](verify_time_face.py) · [Numerical results](time-face.json) · [Evaluated ground states](time-face-ground-states.csv) · [Earlier axial test](AXIAL_READ.md)

## What the count establishes

The [Coles notes](../../GFD_COLES_NOTES.md) describe one inward and three outward faces per tetrahedron and separately identify three 64-position sectors followed by a gate sector. A single Triforce face contains 16 leaves. Assigning a whole 64-position sector to each of the four face amplitudes is an **additional hypothesis**. We test a current configuration without attaching labels to the order in which its constituents arrived. This does not derive a bottom-to-top loading trajectory.

There are two distinct mass indices even before adding dynamics. The fourth sector starts after $3(64)=192$. For the [Paper XIII reflected walks](https://github.com/fielddynamics/research/blob/dd86965ec548b1dedd0447ddbd7bbbf64ac6157e/papers/13-nuclear-binding-bidirectional-sst/Supplementary/pipelines/nuclear_binding_pipeline.py#L124-L245), write $W(A)=\bar\mu_A/\bar\mu_{64}$ for the running mean of $\mu_i=1-2/(1+\sqrt{1+4i^2})$ relative to the 64-step mean. The third reflected branch minus the second, divided by the common energy scale, is

$$W(A-64)-W(A-128)-\tfrac34[W(128)-1].$$

At the paper's 8.756 MeV scale this difference is +61.855 keV per nucleon at 192, +2.725 at 207 and −0.395 at 208. The final switch occurs at integer 208, one 16-position block into the sector. The interpolated crossing is 207.873. These are binding-curve calculations. A decay width would require a coupling to final states.

## Exact result for the two outlets

Use the [Stage VII graph](../hadamard-null-cone-vortex-flywheel/closure-audit/stage_vii.py) with fixed gain $g=1$ and the [Stage VIII directional channel](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/OPEN_THROAT.md). Prepare only the four inner sites of one chamber, $a=(T,s_1,s_2,s_3)$, with $T$ the proposed time-face coordinate. The distinguished label is chosen in the preparation. The Hamiltonian treats all four labels symmetrically.

For the four sign vectors in the rows of $S$, the channel matrix is $Y_4=S/2$. Its projector is $P_4=Y_4Y_4^\dagger=I-\mathbf1\mathbf1^\dagger/4$. Set $\bar s=(s_1+s_2+s_3)/3$. Expanding $a^\dagger P_4 a=\|a\|^2-|T+3\bar s|^2/4$ gives

$$
\boxed{\|Y_4^\dagger a\|^2
=\sum_{j=1}^3 |s_j-\bar s|^2+\frac34|T-\bar s|^2.}
$$

Thus even a perfectly matched fourth face cannot cancel disagreement among the three sides. The full projector $P$ acts as $P_4$ in both inner chambers and vanishes elsewhere. In the undriven problem $\dot\psi=(-iH-\gamma P)\psi$ the initial fractional norm loss per unit time is $2\gamma R$, where $R=a^\dagger P_4a/\|a\|^2$. The closed dynamics at $\gamma=0$ conserve norm for every fill. The bath is an added assumption.

**All-time statement.** Let $E$ inject the four inner coordinates, $U=\exp[(-iH-\gamma P)t]$, and $D=I_4-E^\dagger U^\dagger UE$. Every simultaneous permutation of the four labels in both chambers commutes with $H$ and $P$. Hence $D$ has a common diagonal and a common off-diagonal. The uniform preparation remains permutation invariant and has zero loss, so $D\mathbf1=0$. Consequently $D=\eta(t)P_4$, with $0\le\eta\le1$ by contraction. Fractional loss is exactly $\eta(t)R$ for this entire family of preparations. For $\gamma>0$ it tends to $R$ as $t$ tends to infinity. Indeed every undamped eigenvector must lie in $\ker P$ by norm balance and must be an eigenvector of $H$. Their span reduces both operators, and the injected contrast lies in its orthogonal complement, where all eigenvalues of the generator have negative real part.

**Control using the Origin.** Replace $P$ by $|O\rangle\langle O|$ as a separate experiment. Now every contrast stays orthogonal to the permutation-invariant Origin. The compressed loss is $\xi(t)(I_4-P_4)$ by the same symmetry argument. The initial Origin amplitude vanishes and its derivative is $i(T+3\bar s)$, so cumulative loss starts at $2\gamma |T+3\bar s|^2t^3/3$ before normalization. A rotating triple $(1,e^{2\pi i/3},e^{4\pi i/3})$ with $T=0$ is completely dark at the Origin and fully exposed to the directional channel. This reconciles the two readings of balance. The earlier axial test prepared **outer** sites. Its initial condition differs from this one.

The verifier checks 24 permutations, 1,000 complex preparations and both compressed operators at five times and four loss strengths. Maximum absolute matrix errors were below $3\times10^{-13}$. The common time factor uses linear evolution. The state-dependent Stage VII gain may change that factor between preparations.

## What happens as the fourth sector fills?

For an illustrative occupancy map take $f=(A-192)/64$ on $192\le A\le256$, with $|T|=\sqrt f$ and three unit sides. This assumes occupation proportional to squared amplitude. For coherent sides and relative phase $\theta$,

$$R=\frac{3(1+f-2\sqrt f\cos\theta)}{4(3+f)}.$$

| Sides and fourth face | $R$ at 192 | $R$ at 208 | $R$ at 256 |
|---|---:|---:|---:|
| Aligned | 1/4 | 3/52 | 0 |
| Fourth opposed | 1/4 | 27/52 | 3/4 |
| Sides 120° apart | 1 | 51/52 | 15/16 |

At 208 the same occupancies allow a ninefold difference even with the three sides locked together. Adding a fourth amplitude can improve balance. Nothing here fixes the phase from the isotope. The model also gives nonzero directional exposure at 192 without any fourth occupation.


## A test that eliminates any mass-only correction

Use all 2,548 non-extrapolated [AME2020](https://doi.org/10.1088/1674-1137/abddaf) entries in the repository sample before selecting complete even-even differences. For positive total binding $B$ and two-neutron separation energy $S_{2n}(Z,N)=B(Z,N)-B(Z,N-2)$,

$$
\begin{aligned}
Q_\alpha(Z,N)&=B(Z-2,N-2)+B(2,2)-B(Z,N),\\
J(Z,N)&=Q_\alpha(Z,N+2)-Q_\alpha(Z,N)\\
&=S_{2n}(Z-2,N)-S_{2n}(Z,N+2).
\end{aligned}
$$

A correction $h(A)$ to total binding contributes $h(A-2)-h(A+2)-h(A-4)+h(A)$ to $J$. Subtracting two values of $J$ with the same starting mass cancels **every** such correction, even a discontinuity. A common contribution could coexist with the differences below. It cannot account for them alone.

Across 192 to 194, the five available $J$ values in MeV are Os −0.852, Pt −0.901, Hg −0.687, Pb −0.484 and Po −0.333. This tests a proposed increase in available alpha energy. It does not test every possible change in decay rate.

For each element with data spanning $N=126$ to 128, that step is the largest increase among **all** available even-even steps for the same element. The margin is the step minus the largest step of any other element at the same starting mass.

| Element | Starting and ending mass | $J$ (MeV) | Steps in chain | Same-mass margin (MeV) | Evaluated total half-lives |
|---|---|---:|---:|---:|---|
| Pb | 208 → 210 | +3.276 | 17 | +3.084 | Stable → 22.20 y, mainly beta |
| Po | 210 → 212 | +3.547 | 16 | +3.321 | 138.376 d → 294.3 ns |
| Rn | 212 → 214 | +2.823 | 16 | +2.583 | 23.9 min → 259 ns |
| Ra | 214 → 216 | +2.253 | 15 | +2.008 | 2.438 s → 182 ns |
| Th | 216 → 218 | +1.777 | 14 | +1.533 | 26.0 ms → 122 ns |

The $N=128$ parent leaves an $N=126$ daughter after alpha emission. This is consistent with the established neutron shell closure. For example, Po-212 leaves doubly magic Pb-208. At fixed $A=208$, Pb-208 is classified stable, Po-208 decays predominantly by alpha emission with a 2.898-year half-life, and Tl-208 decays by beta emission with a 3.053-minute half-life. The evaluated extract labels 18 ground states stable between 193 and 224 inclusive. Stable is a data label, not a proof of infinite lifetime.

A positive $Q_\alpha$ permits emission energetically. Barrier penetration, angular momentum and the parent-to-daughter overlap also affect the rate. Beta decay involves a different transition. These descriptive comparisons use central values and overlapping mass differences. They supply neither independent statistical trials nor a fit of the chamber to measured lifetimes.

## Next discriminating calculation

Derive the relative phase and the choice of outlet from separate proton and neutron occupancies, with the same rule for the parent and daughter. A first test is whether that rule places the largest $J$ at **different** masses in the five chains without entering 126 as an input. Then test the same rule at another shell. Assigning a separate phase or loss coefficient after seeing each lifetime would defeat the test.

## Reproduction

Run `python verify_time_face.py --plot` in this directory with NumPy, SciPy, SymPy and Matplotlib. The script verifies the two repository mass-table digests and the bundled 574-row [IAEA LiveChart ground-state extract](time-face-ground-states.csv) for $180\le A\le224$. The [IAEA source](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=all) is a cached 3,386-row snapshot dated 2023-10-18. The optional `--source` argument rebuilds the extract only from the matching snapshot. Later LiveChart evaluations may differ. Half-lives are totals. Mode A in the CSV means alpha decay.
