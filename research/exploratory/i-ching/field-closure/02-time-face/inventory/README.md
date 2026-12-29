# What can the twelve Pascal concentrations carry?

**A conservative encoding of an existing contact state is possible.** It requires redistribution between branches and a particular allocation of local capacity. The arithmetic supplies neither an initial energy nor the relative phase of the two records. Treating the twelve limits as actual point masses encounters a separate divergence in the published static field energy.

## Geometry and scope

Use the [TetB atlas](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/exploratory/i-ching/tetb-coordinates/README.md) and [Pascal convention](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/exploratory/i-ching/pascal-synthesis/README.md). Write $h=2^{n-3}$ and $M=8h-1$. Assign bits $4h,2h,h,\ldots,1$ to the corners specified by a word of length $n$. With corner totals $e_i$, multiplicity $C=M!/\prod e_i!$ and tetrahedral sign vectors $v_i$, the center is $\sum_i e_i v_i/(8h)$. The 12 limiting points are $P_{ij}=(3v_i+v_j)/8$, $i\ne j$.

The two distinct prefixes $ijk$ and $ij\ell$ at each contact have equal mass by exchange of $k,\ell$. Restricting to these 24 branches retains 76.8293% of raw mass at depth three and 99.9974% at depth six. The lost fraction tends to zero. At finite depth we **condition** on the distinct branches for the amplitude experiment. The labels match [Study 21](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/tetrad-comparisons/README.md), whose aperture points $(2v_i+v_j)/3$ differ from $P_{ij}$. A physical transfer between these locations still needs a mechanism.

## An exact transfer and its cost

Pair suffix $a$ on $ijk$ with the relabeled suffix exchanging $k,\ell$ on $ij\ell$. Their conditional weights $p_a$ agree. Distribute any pair $b=(b_+,b_-)$ as $b_a=\sqrt{p_a}\,b$. Disjoint supports and $\sum p_a=1$ make this map $U_n$ an isometry. Both phases are inherited. Equal and opposite records yield the same intensity weights as equal records.

Use the [Study 22](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/aperture-source/source.py) pair radius and extra energy

$$
r^2=|(b_++b_-)/2|^2+\eta|(b_+-b_-)/2|^2,\qquad
V(r)=4\sum_{m\ge3} r^m/m,\quad r<1.
$$

**Added assumption.** A pair of capacity $c_a>0$ costs $c_a^2 V(r_a/c_a)$, where $r_a=\sqrt{p_a}r$. Exact preservation at all small amplitudes requires and suffices that $c_a^2=p_a$. Indeed the cubic and quartic coefficients respectively force the first and second moments of $\sqrt{p_a}/c_a$ under $p_a$ to equal one. The variance vanishes. At this allocation each child consumes the same fraction of its capacity and its gradient equals $\sqrt{p_a}$ times the original gradient.

Extend $U_n$ by the identity on the 36 cell sites. Choosing the enlarged quadratic generator $U_n H_{60}U_n^*$ therefore reproduces the full Study 22 evolution on the image of $U_n$. The change of resolution $U_{n+1}U_n^*$ on that image preserves norm, quadratic energy and nonlinear cost. This construction imposes coherent couplings over many descendants. The original local dynamics have not been shown to implement it, and arbitrary fine states can contain energy outside that image.

Two alternatives give distinct predictions at parent radius $r=1/4$.

| Depth | Unit capacity per child, fraction of extra energy retained | Equal shares of squared capacity, largest $r_a/c_a$ |
|---:|---:|---:|
| 3 | 1.0000 | 0.2500 |
| 5 | 0.4249 | 0.6338 |
| 6 | 0.3201 | 1.0318 |
| 10 | 0.1384 | 7.9079 |

Equal shares leave the allowed domain by depth six. Unit capacities give $\sum_a V(\sqrt{p_a}r)/V(r)\le\sqrt{\max p_a}$, tending to zero since $\max p_a\sim 0.6855843/\sqrt h$. Measuring the response to a fixed pair while changing resolution distinguishes all three proposals.

## How much inventory must change parent?

A split confined to children of their own parent cannot reproduce the raw profile. Let $p$ be one branch's normalized weights and $q$ the next depth's weights summed onto their parents. The minimum fraction changing parent among all nonnegative transport plans is

$$
D_n=\tfrac12\sum_a|p_a-q_a|.
$$

Keep $\min(p_a,q_a)$ at each parent and move the surplus to deficits. This attains the bound without distance constraints. It gives an inventory accounting plan, separate from the coherent amplitude construction. From depths four to five the fraction is 23.9514%, from nine to ten it is 28.9133%. It **does not vanish**.

### Limit calculation

Fix distinct $ij$. By symmetry the same limit holds on either side of the pair. Write $e_i=4h+u$, $e_j=2h+v$, $t=u+v$, $N=2h-1-t$, $e_k=x$ and $e_\ell=N-x$. The bits in $u,v$ are disjoint and $x$ shares no bits with $t$. Divide unnormalized masses by $B_h=M!2^{2h-1}/[(4h)!(2h)!(2h-1)!]$. Each allowed word has relative weight

$$
F_h(u,v)\,2^{-N}\binom Nx,\qquad
F_h=\frac{(2h-1)!(4h)!(2h)!}{N!(4h+u)!(2h+v)!\,2^t}
\ \le 4^{-u}2^{-v}.
$$

At fixed $u,v$ the bound becomes exact in the limit. The centered binomial variable $z=(2x-N)/\sqrt N$ tends to a standard Gaussian independently of each fixed residue modulo a power of two. Indeed for modulus $m$ the nonconstant joint Fourier modes have magnitudes $|\cos(\pi j/m+s/\sqrt N)|^N\to0$ for $0<j<m$ and fixed $s$. Thus the bit exclusion contributes $2^{-\mathrm{popcount}(t)}$. The summable bound gives the limiting normalizer

$$
A=\prod_{b=1,2,4,8,\dots}\left(1+\frac{4^{-b}+2^{-b}}2\right)=1.645864885\ldots
$$

Every bit can be unused or assigned to $u$ or $v$. The split by third label gives the two half-Gaussians with equal weights, since the leading remaining bit goes to $k$ or $\ell$ except on a vanishing tail. Repeated first labels have exponentially small weight by the multinomial entropy gap. They put at least $6h$ in one bin, unlike the entropy-maximizing proportions $(1/2,1/4,1/8,1/8)$ fixed by the three largest bits.

Each child doubles $e$ and adds one unit to one bin. For bounded $u,v,z$ each child binomial factor divided by the parent factor is asymptotically $e^{-z^2/2}/\sqrt2$ by Stirling's formula, since $N'=2N+O(1)$ and $x'=2x+O(1)$. The four $F$ ratios contribute $4^{-u}2^{-v}$ times $1/4,1/2,1,1$. The normalizer ratios tend to one. Therefore

$$
q_a/p_a\ \sim\ \frac{11}{4\sqrt2}\,4^{-u}2^{-v}e^{-z^2/2}.
$$

Only $u=v=0$ can have a limiting ratio above one, precisely when $|z|<d=\sqrt{2\log(11/(4\sqrt2))}$. Tightness of $u,v,z$ and boundedness of $\min(1,q_a/p_a)$ justify computing $1-D_n$ by integration against the limiting parent law. The Gaussian integral gives

$$
\lim D_n=\frac{(11/8)\,\mathrm{erf}(d)-\mathrm{erf}(d/\sqrt2)}{A}=0.293047572\ldots .
$$

The same asymptotics give the maximum weight above by summing the two central binomial entries and dividing by $A$.

## Why physical mass needs a finite width

This test concerns **positive source density**, a separate hypothesis from discrete amplitude inventory. [Proof 43](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/proofs/proof-43-vacancy-energy-field-stiffness-and-the-deep-field-limit/proof.tex) gives $x=|\nabla\Phi|/a_0$, flux magnitude $|J|=a_0 j(x)$ with $j=x^2/(1+x)$ and density $\Psi=a_0^2 E/(4\pi G)$ with $E=x^2/2-x+\log(1+x)$. Because $(E-j^2/2)'=j/(1+x)^2\ge0$,

$$
\Psi\ge |J|^2/(8\pi G).
$$

The flux through an enclosing surface is $4\pi G$ times enclosed mass. For a positive mass $m$ inside a sphere of radius $r$, Cauchy–Schwarz on surrounding spheres through radius $R$ gives

$$
\int_{r<|X-P|<R}\Psi\,dV\ \ge\ \frac{Gm^2}{2}(1/r-1/R).
$$

This already excludes finite positive field energy for a fixed atom. A point source also lies outside [Proof 48](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/proofs/proof-48-recursive-field-closure-and-conservation-of-the-source/proof.tex)'s assumed volume densities. At zero outer Dirichlet data, testing the weak equation with $\Phi$ gives $-I[\Phi]\ge\int\Psi$ because $xj(x)\ge2E(x)$. Including the source term does not cancel this divergence.

**A stronger bound for actual Pascal geometry.** Use unit atlas length. Smooth each center into a positive ball of radius at most $1/(8h)$. For $u=v=0$ the tangent coordinate is $(x-N/2)\sqrt8/(8h)$, where $x$ now denotes the exponent $e_k$. The transverse offset is $1/(8h)$. Capsules around tangent segments of length $L=1/\sqrt h$ and radius $r=1/(4h)$ therefore capture at least a fraction tending to $\mathrm{erf}(\sqrt2)/A=0.5799381\ldots$ of total mass across twelve contacts. These words alone suffice for the bound.

Surround each capsule by offsets out to $R=L$. At large depth they are disjoint and interior. Their areas are $2\pi s(L+2s)$. Integrating the flux bound for mass $m$ in each inner capsule yields, per contact,

$$
\int_{\mathrm{offsets}}\Psi\,dV\ge
\frac{Gm^2}{L}\log\left(\frac{R(L+2r)}{r(L+2R)}\right).
$$

The lower bound grows as $\sqrt h\log h$ for fixed nonzero mass. A fixed physical smoothing scale would avoid this particular obstruction. With a prescribed, fixed admissible source, Proof 48 already conserves its static boundary response under compatible conforming subdivisions. Replacing the source by a new, narrower packet at every depth changes that problem.

## Does the TIME signal survive this refinement?

Yes under the coherent encoding above. Mark a descendant by the missing label of its first three digits. Denote this mask by $E_{t,n}$, and use the adjoint $U_n^*$ for recombination. Then $E_{t,n}U_n=U_nE_t$. In particular

$$
Z U_n^*E_{t,n}U_n\chi=v_t,\qquad ZU_n^*U_n\chi=0.
$$

The phase-reversal test has the same strength at every depth on these states. The ordinary cancellation survives as well. This result uses the prefix face and coherent amplitudes. Choosing a face anew from a finer digit, or counting only intensities, would change the experiment.

## Reproduction

From the project root run **python3 -B inventory/verify.py** with the standard library. [Checks](checks.txt) cover exact integer counts, maximum weights, minimal transport, complex paired gradients and nonlinear cost, and the finite capsule estimate. The continuum statement is an analytic bound. No measured mass, gravity coupling or time law was fitted.
