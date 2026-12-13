# Can a winding stay in TetB?

**Question.** Can an incoming stellated field excite the five internal patterns invisible to the central read, and can they stay preferentially in the receiving TetB after compression?

**Answer for the tested Hamiltonians.** A single shared nonlinear gain preserves the hidden population exactly. Resolving the same gain over four registered labels opens a conversion channel. When an initially empty cell receives a purely polar signal through the Field Origin, inversion symmetry forces an exact **50/50** hidden population in TetA and TetB at all times. A one-sided contact can change the instantaneous split. The recovered linear dynamics still enforce equal long-time averages.

This is an exploratory model study. The symmetry statements are exact within their hypotheses. The contact choices, local response and compression dynamics are proposals. There is no derivation of a nucleon, binding energy, or capture of an entire second cell.

[One-page figure (PDF)](conversion.pdf) · [Trial table](trials.csv) · [Time series](history.csv) · [Seed comparison](seed.csv)

![An initially empty host under a polar Origin link and three one-sided contacts](conversion.png)

## 1. What the existing flywheel permits

The starting points are the [constitutive vertex](../../vertex-research/CONSTITUTIVE_VERTEX.md), [seed recruitment](../../vertex-research/APERTURE_AND_SEED_RECRUITMENT.md), [directional Origin](../../COUPLED_FIELD_ORIGINS.md), [optical port filter](../../OPTICAL_FOUR_PORT_RESONATOR.md) and [capture specification](../../BOUND_FIELD_CAPTURE.md). The two inherited graphs are distinct. The 33-coordinate model has a scalar Origin. The 36-coordinate model has one scalar and three polar coordinates at the same Origin.

Write the twelve outer amplitudes of one chamber as $x_{ij}$, with $i\ne j$ in $\{0,1,2,3\}$. Let $R,L$ take row and column sums and let $T$ transpose the labels. Denote the orthogonal projector onto $\ker R\cap\ker L$ by $P_D$. The internal patterns and the remaining row-closed winding have projectors

$$
P_E=(I+T)P_D/2,\qquad P_{T_1}=(I-T)P_D/2,\qquad
P_Y=I-R^\top R/3-P_D.
$$

Their ranks are 2, 3 and 3 per chamber. $Y$ is the row-closed copy of $T_2$. There are additional $T_2$ copies elsewhere. “Hidden” means invisible to the central linear read in this model. The five patterns per chamber are a subset of the eight row-closed modes.

**Selection rule.** Lift $P_E$ or $P_{T_1}$ to both chambers, extend by zero elsewhere and call the result $Q$. For Stage VII, $[Q,H_0]=[Q,V]=0$ separately. For Stage IX the same holds for $H_{36}$ and its cross block $V$ between the two groups of registered ports, excluding the shared Origin. Thus for any real scalar $g$, even one depending on the entire state and time,

$$
i\dot\psi=(H_{\rm base}+gV)\psi
\quad\Longrightarrow\quad
\frac{d}{dt}\|Q\psi\|^2=i\psi^\dagger[H_{\rm base}+gV,Q]\psi=0.
$$

This also holds locally with intercell contacts annihilated by $Q$ on the host side. A response supported solely on the Origin coordinates cannot directly source these modes either.

**Control.** With unit total norm, put the same winding in A and B at amplitude ratio $1:10^{-4}$. Under the original Stage VII response the B population reaches 0.070033 over $0\le t\le1.5$, while the peak hidden population is below $1.4\times10^{-31}$. The resolved gain below gives 0.071432 and 0.000564 respectively. Seed amplification and hidden conversion are distinct observables.

## 2. An explicit change to the constitutive law

Group the three outer tiles of each star and its adjacent central tile into a registered port. $D_i$ masks port $i$ and its partner in the opposite chamber. These are graph labels, with no assumption that a nucleon sits on a geometric face. Divide an interaction equally between its endpoints,

$$
V_i=\tfrac12(D_i V+V D_i),\qquad
u_i=\tfrac12\psi^\dagger V_i\psi,\qquad \sum_i V_i=V,\quad u=\sum_i u_i .
$$

At the inherited unit constitutive parameter, use

$$
F(x)=4\left[|x|-\chi\ln(1+|x|/\chi)\right],\quad
\chi=59/308,\quad g(x)=F'(x)/2=\frac{2x}{\chi+|x|}.
$$

The **new hypothesis** is a response to each registered read before averaging. Define

$$
F_4=\tfrac14\sum_i F(4u_i),\quad \Delta=F_4-F(u)\ge0,\qquad
\partial_{\bar\psi}\Delta=\sum_i[g(4u_i)-g(u)]V_i\psi .
$$

Convexity gives the inequality. The gradient vanishes for four equal reads. This adds no fitted coefficient, but the partition, functional choice and scale of the trial are assumptions. The Stage VII comparison replaces $F$ by $F_4$. The Stage IX passage below adds only the excess $\Delta$ to the linear model.

**Exact onset calculation.** Let $\omega=(-1+i\sqrt3)/2$, $a=(0,1,\omega,\bar\omega)$ and $Y_{ij}=(a_i+3a_j)/\sqrt{72}$. Then $RY=0$, $P_Y Y=Y$, and $\|Y\|=1$. Prepare both chambers in $Y/\sqrt2$ with all other coordinates zero. This matched state is an algebraic probe, separate from the incoming-field simulations. Three reads are equal. Put $\delta g=g(4u_0)-g(4u_1)$. Only $\delta g V_0\psi$ survives the hidden projection. At unit load the exact coefficients of $t^2$ in the two hidden populations are

| Graph | $u_0$ | $u_1=u_2=u_3$ | $E$ coefficient | $T_1$ coefficient |
|---|---:|---:|---:|---:|
| 33 | $-1/32$ | $-5/288$ | $\delta g^2/96$ | $\delta g^2/256$ |
| 36 | $-1/16$ | $-5/144$ | $\delta g^2/24$ | $\delta g^2/64$ |

Both give **8 to 3** at onset. This is a ratio of squared source strengths for a particular input. The final populations can have a different ratio.

## 3. What actually crosses the Origin?

**Two-cell test.** The guest starts with $Y$ in A. The host either starts empty to isolate loading or already contains the same winding in A to represent two active fields. Both cells retain all 36 coordinates. Write $Z=(\psi_h,\psi_g)$. The linear matrix $h$ contains two copies of $H_{36}$ and a permanent reciprocal link. One new canonical pair $(q,p)$ represents passage through a region of strong interaction,

$$
\mathcal H=Z^\dagger hZ+\tfrac12p^2+e^{-q^2/2}(\Delta_h+\Delta_g),\qquad
\dot q=p,\quad\dot p=q e^{-q^2/2}(\Delta_h+\Delta_g).
$$

The field evolves by $i\dot Z=\partial_{\bar Z}\mathcal H$. All quantities are dimensionless. The Gaussian, unit width and $(q,p)=(-6,1)$ are trial choices. The shared passage modulates each cell separately, so a lone cell can also convert. No link is turned off after loading. The scalar comparison substitutes $F(u)$ for $\Delta$ and the linear comparison omits the compression term. Different forces can give different passage histories. The scalar no-conversion result holds for any history.

### Through the Origin alone

As an explicit diagnostic, replace every direct intercell face link by a unit negative identity between the two cells’ corresponding polar Origin coordinates. This intercell bond is an additional hypothesis. The initial host is exactly empty.

**Equal-sharing theorem.** Let $J$ exchange the two host chambers, fix the scalar Origin, and negate its three polar coordinates. The exact matrix checks give $J^2=I$, $[J,H_{36}]=[J,V_i]=0$ for every $i$. A polar drive lies in the odd eigenspace of $J$. Starting from zero, the host stays there by uniqueness of the evolution, including the state-dependent gains. Consequently, in registered labels,

$$
\psi_B=-\psi_A,\qquad
\|P_D\psi_A\|^2=\|P_D\psi_B\|^2=\tfrac12 N_D,\qquad
N_D=\|P_D\psi_A\|^2+\|P_D\psi_B\|^2 .
$$

This holds separately for $E$ and $T_1$. It constrains a nonzero signal if one is generated. It does not force generation. It concerns chamber populations and the relative sign of their amplitudes. It does not establish a 50% loss, impedance, or an energy quantum.

**What makes a difference.** The three-cycle permuting labels 1, 2, 3 multiplies the guest winding by a nontrivial cube root of unity. Equivariance and global phase symmetry preserve that property. Any invariant linear read, including the scalar Origin and the filtered leg 0, must vanish. Hence coupling all four Origin coordinates reproduces the polar trial for this input. The resolved law gives $N_D=0.0022420504$ for one incoming unit, of which $0.0011210252$ is in B. The full host norm squared is 0.088464 at time 22. The scalar-only Origin link leaves the host empty. With polar transport but a single global gain, the host receives 0.085252 and the hidden population remains zero.

**Counterexample.** The axis winding has labels proportional to $(1+i,1-i,-1+i,-1-i)$. Cycling $0\to1\to3\to2\to0$ multiplies it by $i$. For a polar-only link the symmetry is transitive on all four reads, forcing $u_0=u_1=u_2=u_3$ in each cell throughout. The new source therefore vanishes. The simulated host receives 0.081666 with hidden population below $10^{-18}$. The distinction between the two windings follows from their symmetry, without varying a coefficient.

### Direct contact controls

A filtered contact couples port $i$ of guest A to port $i$ of host B via $-W_c$ and its adjoint, with $W_c=rr^\top/54$, $r=(1,1,1,6)^\top$. It annihilates the hidden subspace. Several matched contacts between the same two cells are a diagnostic for directional inputs, with no claim about a physical packing. The percentages below are fractions of the incoming unit squared norm at $t=22$ with an empty host.

| Filtered labels | Hidden share | Interpretation |
|---|---:|---|
| 1 | 0 | A single contact preserves the host symmetry among the three remaining labels |
| 0, 1 | 0.00203% | The arrangement matters even at fixed contact count |
| 1, 2 | 0.58069% | Two active inputs suffice in this trial |
| 1, 2, 3 | 1.90583% | All three active labels |
| 0, 1, 2, 3 | 1.90583% | Leg 0 is silent under the three-cycle |
| 1, 2 with equal total squared coupling | 0.32775% | Each link scaled by $1/\sqrt2$ |
| 1, 2, 3 with equal total squared coupling | 0.47917% | Each link scaled by $1/\sqrt3$ |

For one filtered input, the host alone has an $S_3$ stabilizer. Its invariant outer arrays have three constants, for row 0, column 0, and the remaining ordered pairs after relabeling. Zero row and column sums force all three constants to vanish. For three symmetric contacts, deleting the Origin coordinates' bonds in both cells still gives 0.68299% hidden. A direct-contact signal alone cannot demonstrate that the field passed through the Origin.

The full optical kernel $W$ provides another control. On an outer zero-sum triplet with zero centre, $W$ acts by $-2/9$. When embedded on one receiving leg, the **transmitted** squared norm has exact fractions $1/4$ in $E$, $3/8$ in $T_1$ and $3/8$ in $Y$. The first two sum to $5/8$. A full port can therefore deliver a hidden component even under linear evolution. This fraction applies to that direct input only.

### Both fields populated

For one filtered contact on leg 1 the host ends with $N_D=0.09547938$ in units of a single initial cell. This is 4.774% of the two-cell total. The host's total squared norm rises by only 0.030797. An empty guest still gives $N_D=0.014571$, and removing the optical link while retaining the shared passage gives 0.024613. A quarter-turn of the guest phase reduces the result to 0.001448. These controls rule out counting the entire host hidden signal as captured guest material.

## 4. What survives after the passage?

With the filtered or Origin-only link, the hidden subspace has no direct external coupling. Once the load is negligible its restricted generator is

$$
H_D=\begin{pmatrix}I&-T\\-T&I\end{pmatrix},\qquad H_D^2=2H_D .
$$

For hidden amplitudes $A_0,B_0$, removing a common phase gives $B(\tau)=B_0\cos\tau+iTA_0\sin\tau$. Thus the free B population has mean $N_D/2$ and radius

$$
\sqrt{\left[(\|B_0\|^2-\|A_0\|^2)/2\right]^2+
         \left[\operatorname{Im}\langle B_0,TA_0\rangle\right]^2}.
$$

For the two-populated-cell reference this gives 0.018925 to 0.076555. For the three-contact empty-host case the range is 0.007010 to 0.012049. The polar-only odd solution has zero radius. Even an asymmetric loading history cannot give a persistent **average** preference for TetB under this free generator. The full optical contact lacks this protection. In its two-populated-cell resolved trial the hidden host total varies from 0.09390 to 0.16671 during the sampled late interval.

**Tail estimate.** For outward motion at $|q|\ge8$, nonnegative $\Delta$ makes $|p|$ nondecreasing. Since $|g|\le2$ and $\|V_i\|\le\|V\|$, the norm of the excess gradient is at most $10\|V\|\|\psi\|$. Integrating the Gaussian tail bounds the remaining change in protected $N_D$ by $20\|V\|\|Z\|^2 e^{-q^2/2}/|pq|$. At the first sampled outward crossing in the reference run the estimate is $1.59\times10^{-13}$ or less, excluding solver error. The integrable perturbation also implies convergence in the interaction picture, so the free time-average result applies asymptotically.

**Energy check.** The free hidden frequencies are 0 and 2. The corresponding populations are the squared norms of $(I-H_D/2)x$ and $H_Dx/2$. For the polar-only result these are 0.00028417 and 0.00195788. Its isolated quadratic energy is twice the latter in model units. No physical energy normalization or bound-state energy below a continuum follows.

## 5. Reproduction and decision

Run from this folder with Python 3, NumPy, SymPy, SciPy and Matplotlib. The supplied archive includes the inherited graph constructors. The verified environment used Python 3.12.14, NumPy 2.3.5, SymPy 1.14.0, SciPy 1.17.0 and Matplotlib 3.10.8.

    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
    python verify.py
    python plot.py

[Exact checks](identities.py) cover the projectors, graph commutators, all 24 simultaneous permutations, inversion, winding eigenphases, onset coefficients and port fractions. [Model](model.py) imports [Stage VII](../stage_vii.py) and the graph-building prefix of [Stage IX](../../verify_coupled_origins.py). [Experiment](experiment.py) contains the Hamiltonian. The [verifier](verify.py) checks directional derivatives, the seeded cell, 34 two-cell cases and three tighter integrations. It also accepts an alternate output directory via the --out option.

DOP853 uses relative tolerance $2\times10^{-11}$ and absolute tolerance $2\times10^{-13}$, with output spacing 0.05. Across the 34 runs the largest sampled absolute norm and energy drifts were $8.34\times10^{-10}$ and $1.57\times10^{-8}$ or less. Tightening relative tolerance to $10^{-12}$ changed the protected population traces by less than $4.1\times10^{-10}$ in the three refinement cases. A second complete run reproduced the three CSV files byte for byte in this environment. These are numerical consistency checks, without comparison to experimental data.

**Research decision.** Keep the selection rules as conditional mathematics. Hold the physical capture claim open. A persistent TetB preference requires a change in the late dynamics or the measured observable. The next discriminating test is whether an independently specified residual interaction admits a stable asymmetric state after the external load recedes, with its chamber-exchanged partner and a consistent energy balance. An initial bias alone cannot satisfy that test here.
