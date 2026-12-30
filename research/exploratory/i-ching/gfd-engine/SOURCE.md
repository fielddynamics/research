# Can closure produce a scalar field?

The signed Yang Hui pattern appears twice. It identifies 24 addresses in the GFD cell, then identifies the 24 changes of lines that couple that pattern to a scalar measurement. **Changing lines 3 and 5 together gives a signal. Changing either alone gives zero mean signal.** The change is applied to the initial data. The free dynamics have yet to supply that operation.

The unmodified signed field transports power and changes the phase of a weak probe. Its direct scalar amplitude stays zero. This separates three physical questions. What can carry energy? What responds to a background? What generates a persistent field when no probe is present?

Open **GFD-Source.html** and choose word 012, then 102 and 000. Compare the shell means and the local magnitudes. In **Hadamard-Field-Lab.html**, Experiments → Closure source gives seven calculations with export. All quantities use model units. The cell has 16 subchannels × 4 faces, two chamber amplitudes at each address and four Field Origin amplitudes. No Newton potential, Poisson solve, or change of the Hamiltonian was added.

## Where a changed line can travel

Use the [six-line address convention](LINE_GATE.md). The normalized signed pattern is placed in the central B chamber. A mask $m$ flips the same lines throughout this pattern, giving $z_m(i)=\chi(i\oplus m)/\sqrt{24}$. Every launch has power 1, linear energy 3 and zero initial amplitude in all 16 parent groups. For the lowest periodic mode, with the sign set by a positive scalar origin, the overlap equals $0.0389934402\,\chi(m)$ on the resolved interface. The [mask proof](LINE_GATE.md) gives the coefficient for any invariant linear read. That result applies after linear evolution because the propagator respects the same symmetry. A nonzero coefficient is needed for a read to detect the pattern.

On the open 17-cell graph the twelve outer positions are $x_{ij}=S_i-S_j$ with length $\sqrt8$. Write $o_{ij}$ and $v_{ij}$ for the complex scalar and vector amplitudes at those origins. Average $o_{ij}$ and $x_{ij}\cdot v_{ij}/\sqrt8$ over the twelve sites to get $O$ and $R$. Average before taking the magnitude. A vanishing average can hide local power.

For the linear engine at zero depth penalty, integer products with $36H$ give zero for both means on $H^j z_m$ through $j=4$. At the next order, for every mask,

$$
\begin{pmatrix} O(t)\\ R(t)\end{pmatrix}
=\frac{(-it)^5}{5!}\frac{16\chi(m)}{81\sqrt{24}}
\begin{pmatrix}1\\-4/\sqrt8\end{pmatrix}+O(t^6).
$$

| Central launch | Contact strength | $|O(1)|$ | $|R(1)|$ |
|---|---:|---:|---:|
| Original, 000 | 0 or 1 | 0 | 0 |
| Line 3 only, 002 | 0 or 1 | 0 | 0 |
| Lines 3 and 5, 012 | 0 | 0.0000529822 | 0.0000789859 |
| Lines 3 and 5, 012 | 1 | 0.0000490336 | 0.0000756649 |

Word 102 reverses both complex means of 012. This sign is a phase reversal. It does not measure attraction or repulsion. The single-line example has nonzero local scalar and radial power. For the original pattern even those local components vanish, and its vectors are tangential by [the 17-cell symmetry proof](SPATIAL_SOURCE.md). That proof reduces 2,244 complex amplitudes to 73 on the alternating subspace.

**Can the transient become static?** Both mean detectors lie in the 118-dimensional invariant subspace. For an integer basis $B$ of that subspace, the matrix $B^T(36H)B$ has full rank modulo 1009, hence also over the reals. There is no zero eigenfrequency in this subspace. Every term contributing to either linear mean oscillates at nonzero frequency, so its infinite-time average is zero. This uses the engine's phase convention and finite open boundary. It leaves open the means of intensities, nonlinear evolution and the infinite-lattice limit. The file **shell_read.py** checks the ranks, all 64 series and the time-one values against independent SciPy integration.

## A phase response without direct emission

The [periodic calculation](RECTIFY.md) uses two sites, all four ports summed at zero crystal momentum, and the normalized lowest linear mode $u$ with energy $E_0$. The unmodified signed background $z$ stays in a four-dimensional subspace. Its projection and the projection of its nonlinear force on $u$ vanish at every time. Use a separate experiment to measure what an existing probe experiences,

$$
w(t)\simeq\frac{z_+(t)-z_-(t)}{2\epsilon},\qquad
z_\pm(0)=z(0)\pm\epsilon e^{i\phi}u,\qquad
\ell(t)=\phi-E_0t-\arg(u^\dagger w(t)).
$$

The probe stays invariant to first order. Indeed the background changes by a sign under relabeling and the derivative of the odd contact force is even. The two probe entries on any occupied contact coincide, so the opposite background signs cancel in the first variation of its radius. The tangent equation on this sector has the Hermitian generator $H+gF(t)$, with $F$ diagonal and equal to $f(r)=r/(1-r)$ on the contact pairs and zero elsewhere. Total probe norm is conserved, although the component along $u$ can fall.

For power 6 initially on signed B, resolved ports, $g=1$ and $\epsilon=10^{-4}$, the lag at time 1 is **0.122412 radians**. The squared projection on $u$ is **0.990837**. The zero-contact control gives zero lag. Varying probe phase gives the same result. This establishes a response to an existing background. It supplies no autonomous scalar emission.

## Does a stronger swing increase the shift?

A uniform interface keeps the signed pump on one site. At $g=0$ the two chamber radii are $m\sqrt{1\pm D\cos4t}$, with $Q=48m^2$ and swing $0\le D\le1$. The cycle length is $T=\pi/2$. Here $m$ denotes amplitude. Use $m<1/\sqrt2$ so all radii stay below the barrier. In the interaction picture the first-order lag is the integral of $g\,u^\dagger F(t)u$. With $\sigma_A,\sigma_B$ the two site weights, this gives

$$
B(D)=\lim_{g\to0}\frac{\ell(T)}{gT}
=(\sigma_A+\sigma_B)\left\langle f\left(m\sqrt{1+D\cos\theta}\right)\right\rangle_\theta
$$

for an infinitesimal probe. Expanding the square root and using $\langle\cos^2\theta\rangle=1/2$ yields

$$
B(D)-B(0)=(\sigma_A+\sigma_B)\frac{m(3m-1)}{16(1-m)^3}D^2+O(D^4).
$$

The small-swing correction changes sign at $m=1/3$. At full swing use $\sqrt{1+\cos\theta}=\sqrt2|\cos(\theta/2)|$. Integrating by the tangent half-angle substitution gives

$$
\frac{B(1)}{\sigma_A+\sigma_B}
=\frac{1+2\arcsin(\sqrt2m)/\pi}{\sqrt{1-2m^2}}-1.
$$

At $Q=6$ a small swing raises the shift and full swing lowers it by about 0.00156 relative to balance. The absolute shift stays positive. The test **source_test.js** compares the formulas with quadrature and with the full solver at $g=0.001$ for three amplitudes and three swings. The resolved interface can transfer pump power to the second site, so this particular crossover law is a uniform-interface control.

## Three checks on a gravitational interpretation

1. **Which energy gravitates?** [Vortex energy](VORTEX_ENERGY.md) compares 70 mixtures. Standing waves and opposite persistent currents in the chosen linear plane share energy and average side-port reception. The variation among ports resolves current magnitude. A positive contact cost favors circular states within that plane, while the nonlinear force also reaches outside it.
2. **What survives averaging?** [Coarse records](REGISTRATION.md) follows 64 → 16 → 4 → 1 groups. Equal initial parent amplitudes, microscopic powers and energies can yield opposite parent power slopes of magnitude 0.0132012. A dynamical reduction needs phase information or memory. Summing local energy and evaluating the energy of the averaged field give different results.
3. **What fixes the coupling?** [Normalization](NORM_AUDIT.md) recovers 21, 17 and 13 in two ways. The two operators can act with opposite signs on the same signed field. The tested instantaneous contact derivative on the 21 contrasts has rank eight. A collective determinant and physical scales remain assumptions in $G=(17/13)\alpha^{21}\hbar c/m_e^2$. The [collective settlement proposal](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/proofs/collective-tetrad-settlement/PROOF.md) supplies additional premises. The engine checks here do not establish them.

## The next experiment

Prepare a localized source in successively larger lattices and a weak, moving wave packet well outside it. Difference opposite probe amplitudes to remove background motion. Measure phase, centroid acceleration and the far-field dependence while varying packet frequency, composition, source energy and handedness. Repeat with a matched standing wave, no source and zero contact coupling. Stop each run before boundary returns. Check whether the inferred response survives increasing separation and lattice size.

A Newtonian interpretation requires a common, attractive acceleration proportional to source energy and falling as $1/r^2$ in three dimensions over a converged range. An independently obtained potential should have a corresponding $1/r$ tail. A local phase delay alone could be refraction. Equivalence across probes, recovery of the physical normalization and relativistic tests remain separate requirements. The I Ching encoding and Yang Hui parity provide repeatable preparations and symmetry tests. Their historical or physical interpretation is an additional question.
