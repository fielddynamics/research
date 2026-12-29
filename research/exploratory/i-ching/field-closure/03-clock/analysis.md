# What survives before the two records meet?

Take TetB tips $w_i$ in the order $---,-++,+-+,++-$, as in [Study 22](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/aperture-source/study.tex). Fix the observer's TIME face opposite tip $t=0$. Its three other tips are $1,2,3$. An address $ijk$ has a fourth, missing digit $\ell$. Write $\chi_{ijk\ell}$ for the sign of that permutation, positive on $0123$.

## Two records at one point

The 24 incidences of [Study 21](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/tetrad-comparisons/study.tex) meet in pairs. The records $ijk\ell$ and $ij\ell k$ land at $X_{ij}=(2w_i+w_j)/3$. The first is on the face omitting $\ell$, the second on the face omitting $k$. For example $1230$ and $1203$ land at the same point. The former is on TIME, the latter on face 3. Exactly six of the twelve contacts have one TIME incidence. Both records at each of the remaining six are spatial.

Let $R$ add the two records at each contact and $M$ replace each entry by the sum of the other two entries in its row. The local load into TetB is $Z=MR$. Define $v_t$ by $(v_t)_{ij}=\sum_\ell\chi_{ijt\ell}$. Its six nonzero entries run along the two orientations of the triangle omitting $t$, with opposite signs. In particular $v_0$ is positive on $1\to2\to3\to1$. Set $V=[v_0\ v_1\ v_2\ v_3]$. Because $V^TV=8I-2\mathbf1\mathbf1^T$, the orthogonal circulation projector is $P=VV^T/8$. The threefold rotational average within this space is $v_tv_t^T/6$.

For incoming coefficients $g_{ijk\ell}$ define $B(g)=Z(g\chi)$, with pointwise multiplication. The two signs are opposite. The sum at each pair therefore tests **only the difference** in coefficients. Since $M$ has eigenvalues $2,-1,-1$ in every row, $B(g)=0$ exactly when every pair has equal coefficients. If $g$ depends only on the missing face, $B(g)=Vg$ by exchanging the last slots. With one TIME rate and three equal spatial rates,

$$
B(g)=(g_T-g_S)v_t.
$$

The same identity holds for any rates invariant under permutations fixing $t$, with $g_T$ the rate when $\ell=t$ and $g_S$ the rate when $k=t$. If $i=t$ or $j=t$, both records have the same rate.

## Three different clock readings

**The local lapse.** The [static time leg](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/proofs/sst-covariant-time-leg/README.md) gives $d\tau=N\,dt$ and $\Phi=c^2\ln N$. The [four-port result](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/proofs/sst-mountain-scale/README.md) extracts a scalar clock and a spatial vector. A geometric TIME label and the scalar mean are [distinct objects](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/em/paired-field-synthesis/chapters/05-polar-axial-and-time-face.md). A single-valued $N(X_{ij})$ gives exactly zero direct contrast even in a gradient. A [common lapse multiplying the entire Hamiltonian](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/g_from_topology/updated-research/gravity-time-recursion-bbp/07-g-native-phase-and-lapse/G_NATIVE_PHASE_AND_LAPSE.md) just changes the time parameter of an autonomous evolution. A mode that vanishes along that entire trajectory remains zero.

**The completion event.** Under the [first-visit rule](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/docs/06-engine-synthesis/08-time-face-completion-clock-and-causal-propagation.md), if a word is treated as a visit order the TIME face completes on distinct visit 3 when $\ell=t$, otherwise on visit 4. Each pair involving TIME thus has different TIME-completion indices. A detector retaining phases $p_3,p_4$ until comparison would give $(p_3-p_4)v_t$. Each word's own incident face always completes on visit 3. Address order as elapsed time, a phase per visit and memory until comparison all require extra premises. The count alone supplies no phase.

**The incoming clocks.** The two inner-cell centers are $(4w_i+2w_j+w_k)/8$ and its partner. They differ by $(w_k-w_\ell)/8$. For an affine clock $N=N_0+G\cdot x$, reading at those centers gives $B=-V a/8$ with $a_i=G\cdot w_i$. It vanishes as the sampled separation shrinks in a smooth field. This is one possible location for a retained phase. The following calculation uses angular measurements.

## What the angular port actually sees

[Proof 45](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/proofs/proof-45-angular-information-in-the-triforce-subdivision/proof.tex) takes 16 angular means on a sphere, one central and three lateral patches per face. [Proof 46](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/proofs/proof-46-conservation-across-the-hexagonal-port/proof.tex) transports the four means of **one face**, central first, by

$$
K=\frac1{27}\begin{pmatrix}21&2&2&2\\6&11&5&5\\6&5&11&5\\6&5&5&11\end{pmatrix}.
$$

It preserves constants and the angular mean with weights $(3,1,1,1)/6$. Both incident records land on lateral tiles at tip $i$ on their respective faces. Across an interface the opposing tile is $k$ on the same face. Every corresponding off-diagonal lateral entry is $5/27$. There is no central versus lateral split between the two incidences. [Proof 47](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/proofs/proof-47-dual-chamber-equilibrium-and-the-squared-vacancy-law/proof.tex) composes nonnegative vacancies and supplies no signed phase rate.

**An exact loss of information.** At fixed $i,\ell$, reversing $j,k$ gives two opposite signs in the same lateral tile. Let $D$ sum those two entries. Then $D\chi=0$. Any linear map after that sum, including $K$, sends the pure signed input to zero. Weighting every record in the same tile equally before this particular sum still gives zero. This tile sum differs from the Study 21 contact sum $R$, which holds $i,j$ fixed. Retaining which pair a record belongs to is essential.

## A concrete way to retain the records

**Proposed bridge.** Apply $K$ to the clock readings on each face. Assign the outgoing rate of lateral tile $i$ on face $\ell$ to the still separate amplitude $b_{ijk\ell}$. Only later apply $R$. The clock is averaged, while the signed amplitude keeps its address. This is the extra coupling used below. Proof 46 neither requires this assignment nor transports 24 coherent records.

For arbitrary lateral rates $g_{i\ell}$ let $C_\ell=\sum_{i\ne\ell}g_{i\ell}$ and $S_i=\sum_{\ell\ne i}g_{i\ell}$. The complete circulation projection is

$$
P B(g)=V(3C+S)/8.
$$

To see this, $v_t^T Z$ is $\chi$ when $\ell=t$, $-\chi$ when $k=t$ and zero otherwise. The first group gives $2C_t$, and the second subtracts the sum over the subarray excluding row and column $t$. The overall total drops out because $V\mathbf1=0$.

## Exact response to a gradient and a tide

Let $n$ be a unit direction and $z=n\cdot w_t/\sqrt3$. Test a rate field $N/N_0=1+\epsilon f(n)$ where $f=z$ or $(3z^2-1)/2$. These are an axial dipole and quadrupole. Write $a_i=w_i\cdot w_t$, giving 3 at $t$ and $-1$ elsewhere. The perturbation means have form $A a_i+B a_\ell$ on lateral tiles and $C a_\ell$ on central tiles. Summing the three laterals gives $(3B-A)a_\ell$. Consequently the angular port's outgoing lateral rate perturbation is

$$
\frac{2A}{9}a_i+\frac{6C-5A+21B}{27}a_\ell.
$$

The first term is common within each contact. The second is the entire source of the signed response. In the following table $\Delta$ is the TIME minus spatial rate per unit perturbation on the six mixed contacts. For a pure signed pattern the load per unit perturbation is $\Delta v_t$.

| Clock profile | Raw tile means | Flat port | Angular port |
|:---|---:|---:|---:|
| Uniform | 0 | 0 | 0 |
| Axial gradient | $-0.502521$ | $-0.794362$ | $-0.830263$ |
| Axial tide | $+0.466038$ | $+0.285421$ | $+0.365144$ |

## Derivation and independent checks

On the reference octant where $x$ is the least coordinate, let $m$ be the mean of $x$ and $p$ the mean of $y$ or $z$ in Cartesian coordinates. Let $h$ be the mean of $yz$ and $q$ that of $xy$ or $xz$. From the appendix of [Proof 45](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/proofs/proof-45-angular-information-in-the-triforce-subdivision/proof.tex),

$$
m=\frac6\pi\left(\frac{\pi}{4}-\frac{\arcsin\sqrt{2/3}}{\sqrt2}\right),\quad
p=(3/2-m)/2,\quad h=\frac2{\pi\sqrt3},\quad q=(2/\pi-h)/2.
$$

For a lateral patch the least coordinate is the one on which $w_i,w_\ell$ agree. Restoring the octant signs gives

$$
(A,B,C)_{\rm gradient}=\frac{(m+p,m-p,-1)}{2\sqrt3},
\qquad
(A,B,C)_{\rm tide}=\left(\frac{h+q}{2},\frac{h-q}{2},\frac2{3\pi}\right).
$$

Indeed the diagonal terms of the axial quadrupole cancel, leaving three signed cross products. The coordinate shared by the two tips selects the product of the other two coordinates. The raw, flat and angular contrasts are respectively

$$
4B,\qquad \frac49(C-2A+8B),\qquad \frac4{27}(6C-5A+21B).
$$

Direct solid-angle quadrature on all sixteen triangles verifies the moments independently for each of the four choices of TIME. The test uses two quadrature orders and compares with the closed forms. The angular response to a tide survives reversal of the axis, while the dipole reverses. A dipole aligned with another tip selects that tip instead. A generic direction gives a mixture.

**What the comparison establishes.** The off-center clock information creates contrast before either transfer. Relative to the flat rule, angular conservation changes the gradient response by $-0.035902$ and the tidal response by $+0.079724$. The flat rule also works under this proposed coupling. Neither result follows from a uniform TIME lapse.

**Relation to our earlier calculation.** The previous $-64/2187$ came from applying $K$ independently to all three address digits of the signed amplitude and then using an unweighted read. That was a different experiment. Here the four physical faces have separate four-tile maps, and the input to each map is a clock field. No three-digit cascade is assumed.

## Two ways to use exactly the same measurements

There is a direct test of whether angular conservation alone forces this effect. $K$ has eigenvalues $1,5/9,2/9,2/9$ and is invertible. Proof 45 recovers any scalar field through spherical harmonic degree three from the original sixteen means. Undo the four port maps, reconstruct that field, and evaluate the clock in the common direction $X_{ij}/|X_{ij}|$ on each incidence.

This procedure gives the same rate to both records and **zero direct contrast** for every such field, including both profiles above. Assigning the outgoing tile rates directly gives the nonzero table. Both use precisely the same angular data. The field reconstruction has been checked on all 16 basis functions with independent quadrature grids. This counterexample explains why a measurement law at the contact is indispensable.

## A clock field from a spherical GFD source

An imposed dipole tests a response. To obtain the profile from a source, use the same exterior spherical equation as [Study 22](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/aperture-source/study.tex) with the [Proof 43](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/proofs/proof-43-vacancy-energy-field-stiffness-and-the-deep-field-limit/proof.tex) constitutive function $\mu(x)=x/(1+x)$. Let $s$ be distance from the mass and $g=d\Phi/ds>0$. Outside the material radius of a spherical body,

$$
\frac{g^2}{a_0+g}=\frac{GM}{s^2},\qquad
g=\frac{GM}{2s^2}\left(1+\sqrt{1+4s^2/r_M^2}\right),\quad r_M=\sqrt{GM/a_0}.
$$

Choose the measurement radius $R_s=r_M=1$ in atlas units as an explicit test scale. Put $\rho=s/R_s$, $\lambda=GM/(R_s c^2)$ and

$$
F(\rho)=\operatorname{asinh}(2\rho)-\frac{1+\sqrt{1+4\rho^2}}{2\rho}.
$$

Differentiation gives the stated field. At direction $n$, a body displaced by $d$ gives

$$
N(n)/N_{\rm ref}=\exp\{\lambda[F(|n-d|)-F(1)]\}.
$$

Use the first variation in $\lambda$ at fixed $r_M/R_s$. A radius $1/16$ keeps all probes outside the body. The potential reference cancels in the linear contrast. This test uses a single isolated source, without an imposed external field or additional ownership model.

## Which direction wins?

Apply angular averaging and the proposed clock assignment. The table reports $v_t^TB(g)/6$ for all four triangles per unit $\lambda$, in the TetB frame $w_0=(-1,-1,-1)$. Put $u=w_0/\sqrt3$. Positive $u$ points toward the tip opposite TIME.

| Source center $d$ | $t=0$ | $t=1$ | $t=2$ | $t=3$ |
|:---|---:|---:|---:|---:|
| Origin | 0 | 0 | 0 | 0 |
| $+u/4$ | 0.304512 | $-0.101504$ | $-0.101504$ | $-0.101504$ |
| $-u/4$ | $-0.361423$ | 0.120474 | 0.120474 | 0.120474 |
| $(1/2,1/4,0)$ | $-0.636888$ | $-0.119700$ | 0.257586 | 0.499003 |

The middle rows are pure $v_0$ responses. The other three projections are each $-1/3$ of the first because the four triangles overlap. The last row uses Study 22's displaced body. The response is mixed and also has a component outside circulation space with norm $0.130401$. These numbers concern the lapse. Study 22's signed normal flux is a separate observable.

**Same source, different clock location.** With $d=+u/4$, using $N(X_{ij})$ instead gives zero direct load for every pair. The incoming angular rates give $0.304512\,v_0$ per unit $\lambda$. Thus the clock location is experimentally consequential even for a fixed field, radius and orientation.

The field fixes the contrast once that location and coupling have been supplied. The distinguished observer face alone has supplied neither the displacement nor a source that aligns with its normal.

## From a rate difference to an evolving triangle

A rate need not be a hopping strength. Suppose independent records retain phase over a comparison interval $\tau$. A pure signed preparation with two axial rates acquires the contact load

$$
(e^{-i\omega_T\tau}-e^{-i\omega_S\tau})v_t.
$$

Its magnitude coefficient is $2|\sin((\omega_T-\omega_S)\tau/2)|$. This assumes a phase reference shared at the start and separate accumulation between comparisons. In the continuously evolving experiment below we add a **relative frequency** on each aperture coordinate while all native links stay active.

Write $H$ for the Study 21 unit generator, $\mathcal N$ for [Study 22's pair gradient](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/aperture-source/source.py) and $y=(b,z_{36})$. The test equation is

$$
i\dot y=Hy+\mathcal N(y)+\operatorname{diag}(g,0_{36})y.
$$

Here $g$ denotes a real frequency offset relative to the common reference. The extra energy $\sum_w g_w |b_w|^2$ makes this a conservative model for fixed rates. A uniform proper-time change of the whole cell is a different operation. Neither an aperture-only frequency term nor its physical scale is derived from the metric action.

## The onset distinguishes three clocks

For an axial profile, denote by $d_1,d_2,d_3,d_4$ the four rates indexed by the position of $t$ in the word. Put $f_r(w)=\chi_w[w_r=t]$. The shell exchanges adjacent slots among the first three, reversing $\chi$. Also $Zf_1=Zf_2=0$, $Zf_3=-v_t$ and $Zf_4=v_t$. In the basis of these four vectors and the TetA and TetB triangles, the linear generator is exactly

$$
\begin{pmatrix}
d_1-1&1&0&0&0&0\\
1&d_2-2&1&0&0&0\\
0&1&d_3-1&0&0&-1\\
0&0&0&d_4&0&1\\
0&0&0&0&1&1\\
0&0&-1&1&1&1
\end{pmatrix}.
$$

Start with $b=\chi$ and an empty cell in this linear calculation. Write $c_t=v_t^T z_B/6$ for the triangle amplitude on the twelve TetB lateral tiles. Multiplying successive powers by $(1,1,1,1,0,0)^T$ gives the first possible terms.

| Clock condition | Leading term in $c_t(\tau)$ |
|:---|:---|
| $d_4\ne d_3$, unequal partners | $-(d_4-d_3)\tau^2/2$ |
| $d_4=d_3\ne d_2$, shared within pairs | $i(d_3-d_2)\tau^3/6$ |
| $d_4=d_3=d_2\ne d_1$, tip only | $(d_2-d_1)\tau^4/24$ |
| All four equal | Zero for all time |

For the displaced axial sphere the point clock gives $d_3=d_4=0.349726$ and $d_2=0.137106$ per unit $\lambda$. Its direct contrast vanishes, yet a later signal is possible through shell mixing. Simply detecting a triangle at a late time cannot establish that the partners had unequal clocks.

## A controlled test with no signed input

Start with the [Study 22](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/aperture-source/study.tex) real TetB lateral load $x_{i\oplus j}$, $x=(1,0,-1)$, all other sites empty. In the pair gradient write $s,d$ for the mean and half-difference and $r^2=|s|^2+\eta|d|^2$. The two responses are $r(s\pm\eta d)/(1-r)$. At full sensitivity $\eta=1$, the unmodified cell develops signed amplitude $\alpha=\chi^Tb/24$ while keeping all triangle amplitudes zero. Simultaneously translating every label by two-bit XOR preserves the state and sign, so every lateral array stays symmetric.

Make two copies at time $0.32$. Leave one unchanged and switch the relative frequencies on in the other without changing the state. For an axial rate profile the exact derivative differences at the switch are

$$
\boxed{\Delta\dot c_t=0,\qquad \Delta\ddot c_t=-(d_4-d_3)\alpha.}
$$

The first derivative still sees the same aperture. Differentiating the lateral equation brings down $-Z(gb)$. The row $v_t^T Z$ is supported on $k=t$ and $\ell=t$ with opposite signs relative to $\chi$. Each of those two groups contributes the same signed sum $6\alpha$ by translation symmetry. This argument works with the nonlinear dynamics active. A switch changes the Hamiltonian energy and must be counted separately from evolution at fixed rates.

| Rate field, unit strength | Predicted absolute curvature change | Full evolution estimate |
|:---|---:|---:|
| Angular dipole | 0.000380775 | 0.000380776 |
| Angular tide | 0.000167462 | 0.000167463 |
| Axial sphere $+u/4$, angular | 0.000139655 | 0.000139656 |
| Same sphere, point clock | 0 | below $10^{-9}$ |

Here $|\alpha|=0.000458619$. With $\eta=0$ the preparation gives $\alpha=0$ and all four predicted differences vanish. Estimates extrapolate three short-time measurements in the full 60-coordinate system.

## Continuous evolution without a switch

With the same initial state, full sensitivity and a dipole of strength $0.1$ from the start, the angular model gives $|c_t|=0.000172143$ at time 1. The corresponding flat rule gives $0.000164573$. The unmodulated control is below $10^{-13}$. All four TIME choices agree after relabeling. The TIME triangle accounts for $13.1\%$ of the **norm** of the projected circulation, so the general drive produces a mixture. Under the weak axial sphere profile, decreasing $\lambda$ from $10^{-2}$ to $10^{-4}$ changes $|c_t|$ from $6.32\times10^{-6}$ to $6.32\times10^{-8}$ in the angular model. The point model also develops a late signal.

**What would settle the physical question?** Read the two phases independently before the pair sum with the TIME axis fixed. Compare a common clock, a reversed gradient and a tidal profile. Look for the predicted change in the second derivative after the same preparation. Independently establish where the clock phase is stored and why it couples to these 24 amplitudes. A signed amplitude and a bond current are different observables. The [current calculation](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/proofs/proof-49-hadamard-quadratures-and-face-vortices/proof.tex) requires relative phase on actual bonds. No persistent current, physical clock calibration or spontaneous choice of handedness has been established here.
