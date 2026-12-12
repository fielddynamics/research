# How an underfilled face drives the opposite end of a vortex

The [follow-up on chamber history](CHAMBER_REDUCTION.md) derives an all-time bound on the axial response and tests all 34,650 orders of four visits per gate.

**Result in the Stage VII cell.** A balanced three-channel vortex leaves both axial centers and the Origin dark. A vacancy on one channel opens all three, with leading amplitudes proportional to $t,t^2,t^3$ respectively. A separate driven experiment shows that changes in the fill can reverse which pulse order produces the larger response at the opposite end. The reversal depends on the time between pulses.

![Bottom-to-top paths and sensitivity to loading sequence](axial-read.png)

[Python verifier](verify_axial_read.py) · [Results](axial-read.json) · [Circulating face](CIRCULATING_FACE.md) · [Stage VII equations](../hadamard-null-cone-vortex-flywheel/closure-audit/stage_vii.py)

## Geometry and preparation

Use [Proof 23's face labels](../../proofs/recursive-triforce-closure/) with the sign convention of the Stage VII core moment. The face centers are $A_i=S_i/3$, $B_i=-S_i/3$. Relative to the axis $-S_0$, projecting the centers and normalizing by the extreme height gives

$$
A_0\ (-1),\quad B_{1,2,3}\ (-1/3),\quad O\ (0),\quad
A_{1,2,3}\ (+1/3),\quad B_0\ (+1).
$$

These heights organize the drawing. The arrows show coupling paths. The Stage VII cell includes cross-chamber matrix entries, so this test cannot establish that everything passes exclusively through the single coordinate $O$. It does not impose a spatial flow speed or a unique upward direction.

Start with the [unit circulating state](CIRCULATING_FACE.md) of frequency $11/10$ normal to face zero. Its lower outer tiles $A_{0j}$ have amplitudes $r(1,\rho,\rho^2)$, with $r^2=75/1232$ and $\rho=\exp(2\pi i/3)$. Here **gate** means a lateral channel whose starting occupation can be varied. The graph couplings stay unchanged. Write $f_j$ for the occupation relative to this reference before a common normalization. Multiply its amplitude by $x_j=\sqrt{f_j}$, then the entire state by

$$
c=[1+r^2(\textstyle\sum_j f_j-3)]^{-1/2}.
$$

## An exact test for incomplete cancellation

The three incoming amplitudes sum to $D=cr(x_1+\rho x_2+\rho^2x_3)$. Using $1+\rho+\rho^2=0$ gives

$$
\boxed{|D|^2=\frac{c^2r^2}{2}\left[(x_1-x_2)^2+(x_2-x_3)^2+(x_3-x_1)^2\right].}
$$

The drive vanishes exactly for equal magnitudes at the prepared phases. Equal depletion also preserves the nontrivial rotational character of the whole state. Both $H_0$ and $V$ commute with the common order-three rotation, and the gain is a scalar. The evolving state stays in that character, so every rotation-fixed site remains zero. Unequal fill breaks this protection. A phase error could also open the axis.

For the three lower magnitudes $\mathbf r$, the [previous circulation matrix](CIRCULATING_FACE.md#what-the-third-order-rotation-retains) gives $\|\dot{\mathbf r}(0)\|^2=3|D|^2/2$. Since $\dot A_0(0)=2iD$, we have

$$
\boxed{|\dot A_0(0)|^2=\frac83\|\dot{\mathbf r}(0)\|^2.}
$$

This ties the initial lateral competition to the axial drive for the specified loading protocol. The left side measures an amplitude derivative squared. The initially dark site's occupation has zero first derivative.

### Same number of occupied subtiles

As a trial translation of the Sierpiński count, let $f_j=m_j/4$ for $m_j$ occupied children of lateral tile $j$. The Stage VII cell resolves each primary channel but has no independent dynamics for those four children. This count-to-occupation rule is a hypothesis.

| Children in the three channels | Total | $\lvert D\rvert^2$ | Upper occupation at model time 1 |
|---|---:|---:|---:|
| 3, 3, 3 | 9 | 0 | 0 by symmetry |
| 4, 3, 2 | 9 | 0.00411410 | 0.00009024 |

Both preparations have identical total occupation in the three lower channels. Only the second opens the axis. This comparison tests distribution across the three channels. It cannot distinguish permutations within one set of four children.

## How the drive travels through the cell

Write $K=H_0+gV$ and use the initial gain $g=g(u)$ from Stage VII. For this load $u=c^2[\chi+(r^2/10)\sum_j(x_j-1)]$ with $\chi=59/308$. For any lower gate $a=A_{0j}$ the first nonzero paths satisfy

$$
K_{A_0,a}=-2,\qquad (K^2)_{O,a}=2+g,\qquad
(K^3)_{B_0,a}=-(2+g+2g^3).
$$

The checker verifies the coefficients and absent shorter paths symbolically for all 24 choices of chamber, face and lateral gate. For the initial state, the symmetric read at each axial site annihilates the original vortex. Terms from derivatives of the gain in the time expansion have fewer matrix factors and cannot reach that site at its leading order. Thus

$$
A_0(t)=2iDt+O(t^2),\qquad
O_{\rm site}(t)=-\tfrac12(2+g)Dt^2+O(t^3),\qquad
B_0(t)=-\tfrac i6(2+g+2g^3)Dt^3+O(t^4).
$$

The first two contributions to the upper coefficient run via the Origin. For the other two paths the pulse travels from $A_{0j}$ to $B_j$, then $A_k$ with $k\ne0,j$, then $B_0$. At unit gain their combined amplitude weight is 2 out of 5. These are interfering amplitudes. The powers of time count shortest coupling paths, with no finite waiting interval implied.

## Does the order of filling matter?

A passive calculation of a fixed state cannot distinguish a history. For an explicit driven test, each lower tile receives one weak additive pulse in its original phase in the frame rotating at $\omega=1.1$. Normalize after each pulse. Compare orders 123 and 132 using the same starting state, gate phases and pulse magnitudes. The pulses occur at $0,\tau,2\tau$ and the upper amplitude is read at $3\tau$. Taking $\tau=2\pi/(3\omega)$ is a trial choice. The carrier frequency alone does not force this cadence.

The table measures $S=|\partial_\epsilon B_0(3\tau)|^2$ at zero common pulse amplitude. It isolates the change in the complex signal from a pre-existing background. It is not the final occupation or an energy efficiency. The JSON separately reports the actual first derivative of occupation, which can have either sign by interference.

| Reference fraction on gate 2 | 123 | 132 |
|---:|---:|---:|
| 100% | 0.179375 | 0.022387 |
| 50% | 0.170663 | 0.027494 |
| 10% | 0.092563 | 0.088396 |
| 1% | 0.023466 | 0.070229 |
| 0% | 0.005871 | 0.047844 |

These are initial fractions. An empty gate can still receive the pulse and fill during the evolution. Both orders touch the same sites but can leave different internal states. Several controls limit the interpretation.

* **Chamber feedback.** Keep the evolving background gain but omit its variation with the pulse. For empty gate 2 the two sensitivities become 0.024590 and 0.022794. The reversal at this cadence depends on the gain response.
* **Which channel is vacant.** Emptying gate 1 instead gives 0.643450 and 0.381410. Emptying gate 3 gives 0.045191 and 0.011941. The same amount is missing in each case. Gate 1 is pulsed first in both orders.
* **Other faces.** Emptying only the intermediate center $B_2$ changes the fully occupied result to 0.138631 and 0.035401. Emptying $A_2$ gives 0.154987 and 0.033446. The lower drive is unchanged apart from common normalization.
* **Handedness.** Reversing circulation and the phases of the probes interchanges the two outputs in the full case. For a vacancy on gate 2 the reflected experiment also swaps the vacancy to gate 3.
* **Timing.** With gate 2 empty, increasing the delay by 5% gives 0.050829 and 0.002432. The stronger order switches again. At simultaneous arrival the first-order pulse sum is independent of sequence.

In the fully occupied state the axial linear response also follows directly from $h(t)=[\exp(-i(K(1)-\omega I)t)]_{B_0,A_{01}}$. The scalar gain variation multiplies a vector of nontrivial rotational character and cannot drive the axial sector to first order. Rotation makes this kernel the same for all three lower tiles. For order 123 the amplitude derivative is $h(3\tau)+\rho h(2\tau)+\rho^2h(\tau)$ up to a common phase. Order 132 swaps the two powers of $\rho$. An underfilled background generally loses this simplification.

## Scope and reproduction

The algebra establishes a response of the prepared cell. The clock, external pulses and subdivision-to-occupation map are model choices. The circulating branch has a [negative energy curvature](PARITY_RESPONSE.md#a-separate-test-on-the-circulating-state). Nothing here establishes ground-state stability, a nuclear energy correction or a physical mechanism that picks the timing.

~~~sh
cd research/isobar-contrast
OPENBLAS_NUM_THREADS=1 python verify_axial_read.py --json axial-read.json --figure axial-read.png
~~~

The script checks 128 unequal loads against the lateral-rate identity and compares the three leading amplitudes with the nonlinear trajectory. For the driven test it integrates the tangent equation and independently checks all 33 complex responses by centered nonlinear pulses of size $10^{-5}$. It checks the spectral kernel at three timings. The stored results include both intermediate rings, the gain control and the undriven populations.
