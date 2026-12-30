# Which route carries the chamber clock?

**The signed transfer uses direct chamber links. The four Field Origin coordinates carry no power in this clock.** Other preparations can send power through the Origin. The periodic TIME vortex even carries a steady current through it with zero relative phase drift between chambers.

The [hourglass lemma](https://github.com/fielddynamics/research/blob/main/research/vortex-hourglass/LEMMA.md) distinguishes the swirl, the flow through a throat and a possible difference of angular rates across it. Its velocity field is a continuum construction. Here we test a candidate identification of the throat with the engine's four Field Origin components. The engine has direct A–B couplings as well. It does not require every signal to pass through the Origin.

## Exact route and matched launches

Use one isolated cell, unit contact strength and zero depth penalty. For diagnostic comparisons only, multiply all Origin links by $\lambda$ and all direct A–B links by $\beta$, symmetrically in both directions. One is native and zero disconnects that route. Let $P$ contain the signed Chinese Pascal pattern $\chi$ on A and B in separate columns. The 24 nonzero signs on each chamber have three distinct digits in the I Ching pairing. The origin links touch tiles with face equal to the first digit, which never occurs on this support. Integer multiplication gives

$$
H_{\lambda,\beta}P=P
\begin{pmatrix}3&-2\beta\\-2\beta&3\end{pmatrix}.
$$

The contact law preserves this subspace because all active pairs on each chamber have equal radii. Thus changing the Origin gain has **exactly zero** effect on the isolated signed clock at every regular amplitude. Cutting the direct links leaves a B-only launch in B. The result applies specifically to this signed subspace of an isolated cell.

Set the B launch to $\chi/2$. In a second run reverse both members of contact $(1,2)$, B012 and B312. This is a phase change of $\pi$ at two addresses. Both launches have total power 6, linear energy 18, identical contact energies and the same early A power $24t^2+O(t^4)$. Both start with zero amplitude and zero first derivative on the Origin. For the reversed pair the second derivative there is $(0,-2,-2,0)$, since $H^2z(0)$ has Origin components $(0,2,2,0)$ and the initial contact multiplier is constant on the occupied support. A third launch uses $\chi^2/2$ and holds the same initial powers while changing the linear energy.

| B pattern | First A peak, Origin cut | First A peak, native | Native fraction in A | Fraction at time 1 with only the Origin route |
|---|---:|---:|---:|---:|
| Signed | 0.787906 | 0.787906 | 1.000000 | 0 |
| One pair reversed | 0.769215 | 0.769281 | 0.814155 | 0.012899 |
| All positive | 0.319833 | 0.297121 | 0.402248 | 0.349119 |

A partial peak marks a turning point. Only the signed preparation completes chamber transfer in this comparison. Matching the initial power, energy and initial growth of A does not determine the subsequent peak time. In the positive control the Origin route visibly changes the timing. The reversed-pair peak varies weakly and nonmonotonically with the Origin gain.

## Steady throat current and relative phase

Separately take the six [periodic circulating solutions](VORTEX17.md) at zero crystal momentum. At site zero let $O$ denote its four Origin coordinates. Measure the outgoing bond sum $J_{A\to O}=-2\operatorname{Im}(z_A^\dagger H_{AO}z_O)$ and the corresponding B sum. For occupied blocks define $\nu_j=-\operatorname{Im}(z_j^\dagger\dot z_j)/\|z_j\|^2$. The difference $\nu_A-\nu_B$ cancels any common rotating frame.

At $\mu=10$, $J_{A\to O}=2.78928\times10^{-5}$ and $J_{B\to O}$ is its negative. At $\mu=30$ the A current falls to $5.96631\times10^{-8}$. The scalar Origin amplitude is below $10^{-12}$ across the samples. The three polar components carry this current. Yet $\nu_A=\nu_B=\mu$ by stationarity, and every phase-invariant state record is constant. A persistent current alone supplies no discrete completion events or relative clock modulation. This comparison does not exclude dynamical shear in a nonstationary field.

Run **OPENBLAS_NUM_THREADS=1 python -B throat18.py**. The audit checks the matrix reduction, the matched initial data, eleven Origin gains and all six circulating states. It locates peaks by the sign change in chamber flux and compares the resulting powers and cut-link endpoints to independent integrations with the JavaScript engine.
