# Three passes and stability of four-port feedback

**Stage IX · Conditional theorem and numerical controls**<br>
[Original static response](README.md) · [Model](reciprocal.py) · [Exact proof](feedback_proof.py) · [Certificate](certificate.txt) · [30 tests](test_reciprocal.py) · [Figure](feedback.pdf)

**Question.** The static Hadamard calculation returned a squared gain of $1/16$ for a prescribed one-sided drive. Does a circulating source maintain that read when the response acts back on it?

**Finding.** A candidate interaction on the existing 36 complex coordinates admits a steady circulating solution. With each ring supplying its own central register, **three passes of a particular four-port average are necessary and sufficient for bounded linear perturbations** at every common winding phase and coupling $1\le\lambda\le2$. The instability lives in the three Hadamard contrast sectors. The common sector misses it.

**Limit.** This is an exact result for a proposed feedback law. The number of passes depends on which lateral tiles feed each central tile. The calculation leaves the electron mass normalization open. It also identifies a problem with the proposed interaction, which conserves energy but generally changes the total squared amplitude.

![Growth rates for three different registrations and a nonlinear comparison](feedback.png)

## 1 · Close the source and response in one Hamiltonian

Use the [original signed cell](../../COUPLED_FIELD_ORIGINS.md), $H$, unchanged in the quadratic term. The [static study](README.md) used a separate density source as a trial. Here the same field $\psi$ supplies the source and receives its feedback. Let $D$ inject the eight central tiles and let $R$ sum the three lateral populations in each ring indexed by chamber and vertex $i$. The columns of $R$ at central tiles and the four origin coordinates are zero. Within each chamber the lateral labels are $(i,j)$ for $i\ne j$.

A turn $C_p$ fixes one of four labels and cycles the other three. Average a complete cycle and then average over the four choices of pole, keeping the mean. With $P=J_4/4$,

$$F=\frac14\sum_p\frac{I+C_p+C_p^2}{3}=P+\frac13(I-P),\qquad
F^n=P+3^{-n}(I-P).$$

The four-point Hadamard transform diagonalizes $F$ with entries $(1,1/3,1/3,1/3)$. This uses the depth-one turn of the [Proof 33 candidate](../../../nuclear/shell-closure-lab/test-88-transition-exchange/proof-33/README.md). Repeating this average on **the same four labels** is a new model choice. It is different from acting once on each digit of a 64-address word. The constant part is retained here because it supplies the scalar drive.

Define the real matrix $K_n=D(I_2\otimes F^n)R$. The proposed dimensionless Hamiltonian and its full equation of motion are

$$\mathcal E=\psi^\dagger H\psi+2\lambda(\Re\psi)^T K_n|\psi|^2,$$

$$i\dot\psi=H\psi+\lambda K_n|\psi|^2+
2\lambda\psi\odot(K_n^T\Re\psi).$$

Here squared magnitudes and $\odot$ act coordinate by coordinate. Differentiation with respect to $\bar\psi$ forces the last term. Dropping it would leave a one-way imposed source. The new term uses a fixed phase reference and a free coupling $\lambda$. No mass, radius, Newton constant or acceleration is used to form this operator.

## 2 · Steady winding and a diagnostic for the mass claim

Let $w_A,w_B$ be the normalized TetA and TetB copies of the **same** winding orientation, with lateral entries $e^{2\pi i(d-1)/3}/\sqrt{12}$ for $d=i\oplus j$. Let $e_0$ select the scalar coordinate of the origin. The exact balanced family is

$$\psi_* = e^{i\phi}(w_A+w_B)/\sqrt2+(\lambda/8)e_0.$$

The symmetric winding has eigenvalue zero, each ring has population $1/8$, and $He_0=-D\mathbf1_8$. The constant drive cancels the origin contribution to the central equations. There is no central amplitude to produce a reverse force at equilibrium. This proves stationarity for every $n,\lambda,\phi$. The prepared lateral norm squared is one. No relaxation or spontaneous preparation is assumed.

| Denominator for the squared origin signal | Ratio | $\lambda=1$ | $\lambda=2$ |
|---|---:|---:|---:|
| Lateral population, fixed at one | $\lambda^2/64$ | 1/64 | 1/16 |
| Squared norm of four pooled, unscaled ring populations | $\lambda^2/16$ | 1/16 | 1/4 |
| Squared norm of the whole state | $\lambda^2/(64+\lambda^2)$ | 1/65 | 1/17 |

The endpoints 1 and 2 deliberately test two normalizations that can return $1/16$. They are not derived constants. The same stability test passes across the entire interval for $n\ge3$. It therefore cannot select which coupling or denominator to use. The equilibrium Hamiltonian itself is zero throughout this family. The cell supplies no rest energy in MeV here. An origin amplitude, a normalized probability and an acceleration ratio are different observables. The $1/17$ in the last entry follows from normalizing by $1+1/16$ and does not independently derive the coupling polynomial.

## 3 · Why looking only at the exchange oscillation misses the problem

Let $d=D(1,1,1,1,-1,-1,-1,-1)^T/\sqrt8$. It satisfies $Hd=3d$. With $|A|^2+|B|^2=1$, the following embedding is invariant for the ring registration,

$$\psi=A w_A+B w_B+b d+(\lambda/8)e_0.$$

Writing $v=\lambda\Re b/\sqrt2$, the full equations restrict exactly to

$$i\dot A=A-B+vA,\quad i\dot B=B-A-vB,\quad
i\dot b=3b+\lambda(|A|^2-|B|^2)/\sqrt8.$$

This family permits changing chamber populations with a constant origin amplitude. The balanced exchange modes in this sector have squared frequencies

$$\omega_\pm^2=\frac{13\pm\sqrt{25+12\lambda^2}}2.$$

They are positive throughout the test interval. The 13 here is $2^2+3^2$ from the exchange gap and the odd central oscillator. It is independent of choosing a parity-polynomial coefficient. Instability in another sector cannot be ruled out with these two frequencies.

## 4 · Exact certificate on the full graph

**Claim.** At $\psi_*$, for any phase $\phi$ and $1\le\lambda\le2$, the real 72-dimensional linearized flow has an exponentially growing mode for $n=0,1,2$. All linearized solutions are bounded for every integer $n\ge3$.

**Decomposition.** Change the row label $i$ to its four Walsh characters while keeping $d=i\oplus j$ fixed. Each character has eight chamber coordinates, including $d=0$ for the central tiles, and one matching origin coordinate. This gives four independent nine-complex-coordinate sectors. The dynamics is real-linear, so each sector requires 18 real coordinates. [The tests](test_reciprocal.py) compare these blocks with the full Jacobian and independently differentiate the nonlinear flow.

For growth exponent $v$ the common-sector polynomial is

$$v^4(v^2+1)(v^2+4)(v^4+13v^2+36-3\lambda^2)
(v^6+58v^4+409v^2+576).$$

The nonzero roots are simple and imaginary. With $x=-v^2$, the cubic roots lie in $(1,2),(5,7),(49,51)$ and the quadratic roots in $(2,4),(9,11)$, clear of the fixed roots 1 and 4. The formal generic rank is 14. Thus the four zero roots have four independent eigenvectors.

Each contrast sector has polynomial $v^2P(x)Q(x)$, with $w=\lambda\,3^{-n}/\sqrt6$ and $r$ one of $\cos\phi,\cos(\phi+2\pi/3),\cos(\phi-2\pi/3)$.

$$\begin{aligned}
P(x)={}&x^4-(42-4rw)x^3+[441-84rw+(2+4r^2)w^2]x^2\\
 &-[1232-144rw+(-18+4r^2)w^2]x+1024,\\
Q(x)={}&x^4-(18-4rw)x^3+[105-44rw-4(1-r^2)w^2]x^2\\
 &-[200-104rw+(-40+20r^2)w^2]x+16+32rw+(-48+16r^2)w^2 .
\end{aligned}$$

[The symbolic calculation](feedback_proof.py) builds the blocks from the archived integer graph and the derivative of the specified ring law. It checks the polynomial identities in two independent variables $a=w\cos\phi$ and $b=w\sin\phi/\sqrt3$.

* **Zero through two passes.** At least one $r\ge1/2$. The exact discriminant of $P$ is negative throughout $1/2\le r\le1$ and $0.04535\le w\le0.82$. This interval contains all the required gains. A nonreal conjugate pair in $x$ gives a pair of exponents with positive real part.
* **Three or more passes.** Here $0\le w\le0.031$. For all $-1\le r\le1$ the four roots of $P$ lie separately in $(1,1.87),(1.87,3),(10,14),(14,34)$. Those of $Q$ lie in $(0,1),(3,5),(5,7),(7,10)$. The certificate verifies opposite signs at each pair of endpoints. All eight roots are simple and positive. The symbolic rank over the rational function field is 16, so the rank cannot exceed 16 on specialization. The double zero therefore has two eigenvectors. This excludes secular growth from Jordan blocks.

**How the interval proof works.** For a polynomial on $[l,h]$, substitute $(l+hz)/(1+z)$ and clear the denominator by its degree. Strictly positive coefficients prove positivity including both endpoints. The certificate applies this operation separately to $r$ and $w$ with rational endpoints. The proof uses no sampling to infer a sign. It is a sufficient interval certificate, without claiming an optimal continuous coupling cutoff. The result concerns linear stability of the specified branch. It does not establish nonlinear orbital stability or attraction.

## 5 · Challenge the registration and the conservation law

**Which three tiles feed a port?** Hold $H$ and the balanced state fixed. In the ring model each central label $i$ receives the three lateral intensities with that vertex. A second choice uses the three tiles in the same face, grouped by $j$. A third takes all six actual lateral neighbors of the central tile with weight $1/2$ each. All three give the same steady drive. Their behavior under perturbation differs.

| Registration | No averaging | One pass | Two passes | Three passes | Four passes |
|---|---:|---:|---:|---:|---:|
| Rings | 0.33822 | 0.04329 | 0.01425 | 0 | 0 |
| Faces | 0.35285 | 0.05313 | 0.01648 | 0.00442 | 0 |
| All adjacent lateral bonds | 0.07693 | 0.00367 | 0 | 0 | 0 |

Entries give the largest sampled real growth exponent at $\lambda=2$ across 72 equally spaced phases. Zero denotes below numerical resolution. Only the ring row has the full interval proof above. The other two are numerical controls. [Full table](feedback_routes.csv) · [Phase and coupling sweep](feedback_stress.csv)

**Nonlinear check.** Start each run with the same perturbation of norm $10^{-6}$, selected from the fastest growing eigenvector of the unaveraged second contrast sector at $\phi=0$, $\lambda=2$. By dimensionless time 36 the distance to the equilibrium is 0.181 without averaging and about $1.016\times10^{-6}$ after three passes. The one- and two-pass runs on this same seed also remain small over this short interval. The exact instability need not grow quickly or overlap that seed. The [time series](feedback_time.csv) records the Hamiltonian, norm and origin signal separately.

**Conservation control.** The cubic interaction fixes a reference phase, so $\|\psi\|^2$ need not be conserved away from the special sector. The unaveraged trial changes it from 1.0625 to about 1.0734. As a separate test replace the interaction by the globally phase-invariant expression

$$2\lambda\,\Re[o\,\psi^\dagger K_n|\psi|^2],\qquad o=\psi_{O,0}.$$

This conserves total squared amplitude. But on the same unit winding plus an unknown scalar origin $o$, the central equation reduces to $(\lambda/8-1)o=0$. For the tested range the only stationary solution of this form has zero origin signal. At $\lambda=8$ the amplitude is undetermined. This counterexample addresses one specific completion. It does not exclude all phase-invariant interactions.

## 6 · Decision and next target

The four-port average suppresses contrast by $1/3$ per pass without reducing the uniform response. That explains how the same measured steady signal can hide qualitatively different growth rates. It supplies a discriminating test for a future closure model. It does **not** identify the three passes with three physical sweeps of the Sierpiński hierarchy. All probe choices and feedback terms need independent justification.

The remaining target is a phase-invariant interaction with a conserved source, derived from the existing contact geometry and a specified boundary lapse variation. Test whether it selects both the ring registration and the normalization without imposing either. The [prior conditional mass calculation](README.md) is unchanged.

## Reproduction

Use Python 3 with NumPy, SciPy and SymPy. Matplotlib is needed only for the figure. From this directory run

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B reciprocal.py
python3 -B feedback_proof.py
OPENBLAS_NUM_THREADS=1 python3 -B -m unittest discover -v
python3 -B plot_feedback.py
~~~

[31 algebraic certificate checks](certificate.txt) are included in one of the [30 feedback tests](feedback_checks.txt). The [62-test suite](all_checks.txt) includes the preceding 32 static tests. These checks validate the model calculations. There are no new experimental mass data.

**Context.** [Four-port static response](README.md) · [Constitutive vertex](../../vertex-research/CONSTITUTIVE_VERTEX.md) · [Registered sector conversion](../sector-conversion/) · [Clock universality](../../../g_from_topology/updated-research/gravity-time-recursion-bbp/03-g-native-clock-universality/G_NATIVE_CLOCK_UNIVERSALITY.md)
