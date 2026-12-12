# Calculating a three-gate fill with and without chamber history

The [oxygen-16 follow-up](OXYGEN_CONFIGURATION.md) separates the transient pulse response from a stationary nuclear state and gives an order-independent shape comparison.

**Research result in Stage VII.** The full nonlinear cell splits into small linear blocks sharing one scalar feedback value. For independent preparations, only 35 calculations are needed to reconstruct all 125 three-gate fills. For a sequence of weak pulses, one complex number per delay gives the interaction between every earlier pulse and the next one.

With four pulses per gate at a trial spacing of one third of the reference period, **11 33 22 11 33 22** minimizes the mean occupation available to the axis over all 34,650 orders, up to cyclic relabeling. It also minimizes the directly calculated mean occupation at the upper center. The result is conditional on the preparation, drive, timing and quantity minimized. No nucleon or binding-energy identification is assumed.

![Gate schedules and axial weight after each pulse](gate-memory.png)

[Block verifier](verify_chamber_reduction.py) · [Independent fill results](chamber-reduction.json) · [Sequence verifier](verify_gate_memory.py) · [Sequence results](gate-memory.json) · [Earlier axial experiment](AXIAL_READ.md)

## How a chamber remembers an earlier gate

Use the [33-amplitude cell](../hadamard-null-cone-vortex-flywheel/closure-audit/stage_vii.py) and [circulating state](CIRCULATING_FACE.md) with $g=1$, frequency $\omega=11/10$, $T=2\pi/\omega$. The three outer tiles on the bottom face have relative phases $p=(1,\rho,\rho^2)$, where $\rho=\exp(2\pi i/3)$. Let $R$ cycle the three lateral labels on the entire cell while fixing the axial label. The projector $Q=(I+R+R^2)/3$ acts on **33 chamber amplitudes**. The earlier 64-address projection is a separate construction.

Both $H_0$ and $V$ commute with $Q$. The free evolution $i\dot z=[H_0+g(z)V]z$ therefore conserves

$$
W=\|Qz\|^2,\qquad |A_0|^2+|O|^2+|B_0|^2\le W.
$$

The inequality holds because the three sites on the axis are fixed by the rotation. The rest of $W$ can occupy symmetric combinations elsewhere. $W$ can change at a pulse. In particular, a norm-preserving loading step $z'=(z+\delta)/\|z+\delta\|$ gives exactly

$$
W'=\frac{W+2\operatorname{Re}\langle Qz,Q\delta\rangle+\|Q\delta\|^2}
          {1+2\operatorname{Re}\langle z,\delta\rangle+\|\delta\|^2}.
$$

The cross term distinguishes constructive and destructive loading. Two states with the same $W$ can respond differently to the next gate.

### One kernel for the whole weak-pulse sequence

In the frame rotating at $\omega$, pulse gate $j$ by $\epsilon p_j e_j$ and normalize. Here $e_j$ is the coordinate vector for that tile. The reference $Z$ has $QZ=0$, and $QVZ=0$. To first order the normalization correction and the variation of the gain multiply vectors annihilated by $Q$. All three gate vectors have the same projection $b=Qe_j$, with $\|b\|^2=1/3$.

Thus for pulse labels $j_n$ and spacing $\tau$, the exact first variation immediately after each pulse obeys

$$
y_0=0,\quad y_n=U y_{n-1}+p_{j_n}b,\qquad
U=\exp[-i(H_0+V-\omega I)\tau].
$$

The score $w_n=\|y_n\|^2$ is the weak-pulse limit of $W_n/\epsilon^2$. Unitarity gives the scalar update

$$
\boxed{w_n=w_{n-1}+\frac13+
2\operatorname{Re}\left[\bar p_{j_n}\sum_{m<n}p_{j_m}\,h_{n-m}\right]},
\qquad h_\ell=b^\dagger U^\ell b.
$$

For twelve pulses there are just eleven nonzero lags to calculate. The coefficients are determined by the native spectrum and the chosen timing. At $\tau=T/3$ the first is $h_1=-0.238409-0.094636i$. Repeating a label therefore reduces the weight after the second pulse from $1/3$ to about $0.190$. Later steps also depend on earlier lags. Simply choosing the smallest next $w$ gives 111133222233 with mean 0.634274, considerably above the global minimum.

### Exhaustive comparison

Give each gate four visits, representing the four lateral subtiles available per channel. The center is already specified. Stage VII has no independent secondary-tile variables, so individual visits are weak probes. The number of distinct gate strings is $12!/(4!)^3=34{,}650$. Each entry below is a mean over 12 intervals divided by squared pulse amplitude in the weak limit.

| Gate order | Mean $w$ | Upper center, continuous | All three axial sites, continuous |
|---|---:|---:|---:|
| 11 33 22 11 33 22 | 0.261274 | 0.016004 | 0.073606 |
| 123 123 123 123 | 0.489683 | 0.047981 | 0.128438 |
| 1111 2222 3333 | 0.718640 | 0.041180 | 0.143686 |
| 132 132 132 132 | 3.976718 | 0.044634 | 0.626834 |

For each of the two site selections $P$, the script also ranks all orders by $y_n^\dagger U^\dagger P U y_n$ and by its continuous counterpart averaged over the next interval. In the eigenbasis with energy differences $\Delta$, the integral multiplies $P_{ab}$ by $\exp(i\Delta\tau/2)\operatorname{sinc}(\Delta\tau/2)$ using $\operatorname{sinc}x=\sin(x)/x$. All five rankings have the same three minimizers at this delay, related by cyclic relabeling. The displayed numbers are response coefficients, so they may exceed one.

The paired order was not imposed. The first pulse label is a convention. Reversing the prepared circulation and conjugating the pulse phases swaps gates 2 and 3. In the full nonlinear equation with positive pulse amplitude $10^{-5}$ the four mean weights divided by $\epsilon^2$ are 0.261271, 0.489674, 0.718625 and 3.976626. The finite-pulse check applies to the tested schedules. The exhaustive ranking uses the linear response.

| Delay relative to $T/3$ | Best order starting with 1 for mean $w$ | Minimum |
|---:|---|---:|
| 0 | 1,296 tied across all starting labels | 0.222222 |
| 0.50 | 132131321322 | 0.376685 |
| 0.95 | 113322113322 | 0.366660 |
| 1.00 | 113322113322 | 0.261274 |
| 1.05 | 111222333123 | 0.343472 |

The carrier period provides a test scale. It does not force a filling clock. Nor does conservation of $W$ force a system to minimize $W$ under external loading. A physical derivation still needs a source, a loading condition and a reason to favor suppression or transmission.

## Reducing the full nonlinear cell

Use the [collective modes](../hadamard-null-cone-vortex-flywheel/closure-audit/flywheel-frame/REPORT.md) and split by parity under chamber exchange. Each 16-tile chamber has 12 off-diagonal outer coordinates and four inner coordinates. The Origin is exchange-even. The following split holds for arbitrary states, including partially occupied faces.

| Sector | Coordinates per parity | Dimensions in both chambers |
|---|---|---:|
| Uniform outer and inner, plus Origin in even sector | 3 even, 2 odd | 5 |
| For each of three zero-sum axes $q$, outer $a q_i+b q_j$, inner $c q_i$ | Three copies of dimension 3 | 18 |
| Outer arrays with zero rows, zero columns and zero diagonal | Symmetric 2, skew 3 | 10 |

The verifier constructs mutually orthogonal rational bases for these subspaces, checks their dimensions sum to 33 and proves closure under **each** matrix $H_0,V$ by exact matrix multiplication. On the last sector $H_0=I$ and $V$ acts by $-\sigma X^\top/2$ at exchange parity $\sigma$. With orthonormal basis matrices $B_\alpha$ and coordinates $z_\alpha$, the evolution is

$$
i\dot z_\alpha=(H_\alpha+gV_\alpha)z_\alpha,\qquad
u=\tfrac12\sum_\alpha z_\alpha^\dagger V_\alpha z_\alpha,\qquad
g=\frac{2u}{59/308+|u|}.
$$

The largest individual block is $3\times3$. All blocks feel the same scalar gain. This is an exact organization of the 33 degrees of freedom, with no truncation or assumption that the gain is constant.

## When can a fill be replaced by two numbers?

![Independent preparations compared by axial weight and upper occupation](chamber-reduction.png)

Consider the [independent preparations](AXIAL_READ.md) where gate $j$ has $m_j=0,\ldots,4$ occupied children and $x_j=\sqrt{m_j/4}$. Use $r^2=75/1232$, $c^{-2}=1+r^2(\sum x_j^2-3)$ and define

$$
\mu=\tfrac13\sum_j x_j,\qquad
d=\tfrac13(x_1+\rho x_2+\rho^2x_3).
$$

In the three rotational sectors the initial bottom-face multipliers $x_jp_j$ decompose into a uniform part $d$, a forward part $\mu p_j$ and a reverse part $\bar d\,\bar p_j$. The rest of the initial vortex is in the forward sector. The invariant weight is

$$
W=3c^2r^2|d|^2=\frac{c^2r^2}{6}\sum_{i<j}(x_i-x_j)^2.
$$

The two real numbers $\mu,|d|$ determine $c$ and all axial **occupations** for this family. To see why, changing $d$ by a phase multiplies the uniform and reverse sectors by opposite phases and leaves the forward sector unchanged. This operation commutes with $H_0,V$, leaves $u$ unchanged, and is therefore a symmetry of the full nonlinear flow at every time. The axial complex amplitudes acquire the phase of $d$. To reconstruct individual gate amplitudes one must keep that phase. General loading histories are outside this two-number result.

The verifier solves the small blocks once for each sorted triple, then reconstructs all $5^3=125$ labeled cases from $\binom73=35$ representatives. Against separate full-cell evolution over one reference period at 129 times, the maximum difference in any complex amplitude was $1.42\times10^{-10}$ or smaller. The general block decomposition also matched eight unrelated complex initial states to within $3.4\times10^{-10}$.

### What the balanced walk optimizes

At fixed total $M=\sum m_j$, $c$ is fixed and $W$ decreases as $\sum\sqrt{m_j}$ increases. Strict concavity makes it optimal to keep the counts within one of each other. Filling one gate to capacity at a time gives the opposite extreme. Rotating evenly gives $W=0$ after entries 3, 6, 9 and 12. Every block of three can choose any permutation, yielding $(3!)^4=1{,}296$ minimizing orders. The serial extreme has six.

Under this independent preparation convention the mean $W$ over the 12 successive counts is 0.001324 for a balanced walk and 0.011837 for the serial walk, a factor of 8.94. This ratio cannot be used as a dynamical enhancement. Each prefix is initialized afresh. At a single sampling time even the ordering of upper occupations can change. At $T$, fill 4–4–0 gives 0.00002298 and 3–3–2 gives 0.00003132 even though the latter has a much lower bound.

### Can the rotating state resolve a tie?

As a conditional algorithm, first select a least-filled gate. When two tie, use the first nonzero difference of their occupation rates. For fills $(m+1,m,m)$ with $m>0$, the [lateral rate law](CIRCULATING_FACE.md) favors the second gate for forward circulation. When both neighbors are empty, both first derivatives vanish. The distinction appears at cubic order.

Start from $(m,0,0)$, $x=\sqrt{m/4}>0$. In the forward preparation $K=H_0+gV$ gives, for $j=2,3$,

$$
(Kz)_j=cr(-x+g p_j/10),\qquad
(K^2z)_j=cr[5x+g(145g-223)p_j/75].
$$

Reflection exchanging the two empty gates followed by complex conjugation fixes this initial state, so the gain is even in time and $\dot g(0)=0$. Expanding the two occupations gives

$$
|z_2(t)|^2-|z_3(t)|^2
=\sqrt3(cr)^2x\,g(371-290g)t^3/150+O(t^5).
$$

The coefficient is positive for all four allowed nonzero $m$ and reverses under conjugation. At $(1,0,0)$ it is 0.029459. At every exactly balanced reset the three gates are equivalent, so starting each round at label 1 is external. With that convention the local tie-break reproduces 123 repeated four times. It does not solve the history-dependent optimization above.

## Reproduction

Use NumPy, SciPy, SymPy and Matplotlib from the repository root.

~~~sh
cd research/isobar-contrast
OPENBLAS_NUM_THREADS=1 python verify_chamber_reduction.py --json chamber-reduction.json --figure chamber-reduction.png
OPENBLAS_NUM_THREADS=1 python verify_gate_memory.py --json gate-memory.json --figure gate-memory.png
~~~

The two scripts test different preparations. The first scores each count triple independently. The second carries the complex amplitudes forward between loading events. Neither establishes nuclear pairing or a binding-energy scale.
