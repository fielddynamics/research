# Test 82 · A four-channel phase reversal from Stage VII

**Result.** There are prepared solutions of the [unmodified 33-site equations](../../../hadamard-null-cone-vortex-flywheel/closure-audit/stage_vii.py) which reverse precisely the four middle coefficients of [Test 81](../test-81-graded-pair-response/) relative to the other 17. This construction uses existing modes and their beating. The proposed extra two-register Hamiltonian in Test 81 is unnecessary for this encoded operation. The encoding, branch and observation time are chosen externally. They are not derived properties of nuclei.

[Algebra](algebra.py) · [Evolution](echo.py) · [Tests](test_echo.py) · [Experiment](experiment.py) · [Summary](results.json) · [Sensitivity](sensitivity.csv) · [Mass results](responses.csv) · [Alpha comparison](alpha.csv)

## 1 · Build the two frequencies around the vortex

Write $H_0,V$ for the native operators and $u=\psi^*V\psi/2$. At default parameter $\tau=1$ the graph obeys

$$i\dot\psi=(H_0+g(u)V)\psi,\qquad g(u)=2u/(\chi+|u|),\qquad \chi=59/308.$$

The [Test 55](../test-55-native-settlement/) even vector sector contains three copies of the same pencil $A+gC$ with metric $G$. These letters are the three-by-three matrices in stage_vii.py. Let $\omega(g)$ be the top eigenvalue, $x^TGx=1$ its normalized profile, and $B$ the three orthonormal columns obtained by applying the inherited embed function to the three coordinate axes and this profile. All three columns have the same spatial profile, up to polarization. They include circular vortex combinations.

$$
(H_0+gV)B=\omega B,\qquad B^*VB=2h I_3,\qquad h=x^TGCx/2=\omega'(g)/2.
$$

The last identity follows by differentiating the simple eigenvalue of the reduced pencil. Use $G$ for the normalization in that derivative.

**Reference modes.** Choose a four-by-four array $Y$ with zero diagonal, row sums and column sums. There are 12 free off-diagonal entries before the constraints and seven independent constraints, leaving five. For $s=\pm1$ put $Y$ on the outer tiles of A and $-sY^T$ on the outer tiles of B, with all inner tiles and the center zero. Normalize the resulting basis as $W_s$. The lateral V-shaped sums cancel at the inner tiles. Each remaining outer site sees the negative of its own amplitude from the other two row entries before the hopping sign is applied. The cross bond is $-1/2$ times the transpose. Hence

$$
H_0 W_s=W_s,\qquad VW_s=(s/2)W_s .
$$

These two spaces are mutually orthogonal and orthogonal to $B$. The tests verify all these identities against the full matrices, over the rationals before normalization. The five directions in each reference space are invisible to an inner-only detector.

## 2 · Keep the nonlinear gain constant for every input

For $0<h\le 1/4$, set $w=1/2+2h$, $u_*=\chi g/(2-g)$ and $N=u_*/h$. For arbitrary complex vectors $b,d$ of dimensions 3 and 5 satisfying $\|b\|^2+\|d\|^2=1$, prepare

$$
\psi(t)=\sqrt{N}\left[
e^{-i\omega t}Bb+\sqrt{w}\,e^{-i(1+g/2)t}W_+d+
\sqrt{1-w}\,e^{-i(1-g/2)t}W_-d\right].
$$

This is an exact nonlinear trajectory. The reference has overlap per unit norm $(2w-1)/4=h$. All cross terms of the overlap vanish. Thus $u(t)=Nh=u_*$, independently of the payload, and the original gain law produces $g$ throughout. The two reference components must carry identical data in consistent bases. A wrong weight generally changes the gain.

## 3 · Derive the return time

The references recombine at $T=2\pi n/g$ with common phase $(-1)^ne^{-iT}$. Set $\omega=1+mg/(2n)$, where $m+n$ is odd. The vector then returns with the opposite sign. Substitution in the native cubic at $(n,m)=(4,1)$ gives

$$
\det(A+gC-(1+g/8)I)=g(1715g^2+12340g-15456)/2560 .
$$

Its unique positive nonzero root is $g_*=1.08799745144233$. The squared norm $N=1.05039184744$, reference fraction $w=0.93512273396$ and time $T=23.10000009228$ follow from this root. Time is dimensionless. No nuclear datum enters this calculation.

At the $j$th recombination, divide by the reference phase. The relative multiplier is $z_j=e^{3\pi i j/4}$. It takes eight recombinations to return to the identity. At $j=2$ the multiplier is $-i$. For real records a coherent in-phase read gives zero in those channels while their quadrature retains the information. At $j=4$ the complex amplitude itself changes sign.

### Transport through the graded null rotation

Take the 21 orthonormal orbit sums of Test 81. Send its four depth-2 entries to vector slots and the other 17 to reference slots. For a unit input our explicit construction uses five independent cells. Each of the first four holds one middle entry. Each cell carries up to four other entries plus one reference amplitude equal to the square root of the unused norm. These five auxiliary amplitudes are discarded on decoding. No coupling between cells is added. Normalizing and filling each input is a nonlinear preparation, so the construction does not give a linear isometry from 21 arbitrary complex numbers to a single oscillator.

With $Q,D_2,\Pi,\mathcal M_s(a)$ as in Test 81, the decoded operation is

$$
U_j=\Pi+(z_j-1)QD_2,\qquad U_j\mathcal M_1(a)=\mathcal M_{z_j}(a).
$$

In particular, after four turns this is the exact **total four-vector sign** required by the [null rotation proof](../../../../proofs/g-null-rotation/). The null shear must already be present in the input for the second identity to describe a full shear. The sign acts on the modes selected by the preparation. The native dynamics do not perform the initial Walsh transform or decide which isotope occupies each slot.

## 4 · Why four turns?

This selection uses a local criterion of **no exponentially growing linear mode at any vector fraction** within this construction at the default parameter. Let $p=\|b\|^2$. Move to the rotating frame at $\omega$ except on the two joint reference eigenspaces, where the frames follow their own frequencies. The generator commutes with these changes of frame. The three vector polarizations and the five reference labels allow a constant unitary change to a real stationary representative. For $D$ the resulting shifted linear Hamiltonian and $v=V\psi(0)$ the real linearization is

$$
\begin{pmatrix}0&D\\-D-g'(u_*)vv^T&0\end{pmatrix}.
$$

The reference components are in the kernel of $D$. For nonzero growth exponents one projects the position perturbation off that kernel. Only the two directions transverse to the top profile in one vector copy can change their stability. There $-D$ is positive definite. A rank-one subtraction from $-D$ first loses definiteness when $g'(u_*)Np\,v_0^T(-D)^{-1}v_0=1$, with $v_0$ the transverse projection of $V$ on the unit bright state. Second-order eigenvalue differentiation gives $v_0^T(-D)^{-1}v_0=\omega''(g)/2$. Thus the threshold is

$$p_{\rm crit}=2/[g'(u_*)N\omega''(g)].$$

[algebra.py](algebra.py) uses implicit derivatives of the cubic and exact radical comparisons. The top eigenvalue of the metric-symmetrized affine pencil is convex. Its secant slope $(\omega-1)/g$ on $0<g<2$ is between $-1/6$ and $1/2$ by the initial derivative and the upper endpoint test. This limits the candidate integers.

| Turns and numerator | Outcome |
|---|---|
| 1, 0 | Exact echo but $p_{\rm crit}=0.707478$. The vector endpoint has growth rate 7.21550. |
| 2, 1 | $h=0.34612$ exceeds the reference maximum of 1/4. |
| 3, 0 or 2 | The first repeats the unstable solution. The second needs $h=0.42938$. |
| 4, −1 or 3 | Negative $h$ or $h>1/4$. |
| **4, 1** | **Admissible, with $p_{\rm crit}=1.48070>1$.** |

This minimality is limited to the specified top branch, two reference spaces, equal-gain encoding and stability criterion. There can still be secular phase drift. The largest one-cycle linear amplification among nine sampled fractions was **30.89**. The fast branch is numerically unusable near pure vector input at ordinary precision. Its exact algebraic solution still exists.

**Simulation.** Sixteen seeded complex records were encoded and evolved through 80 integrations of all 33 original nonlinear equations with DOP853. Maximum decoded Euclidean error was $8.30\times10^{-11}$ or less. This checks the controlled preparation in simulation, without demonstrating a physical readout or noise-tolerant computer.

## 5 · The energy follows a different coefficient from the sign

The conserved energy is $\mathcal H=\psi^*H_0\psi+F(u)$ with $F(u)=4(|u|-\chi\log(1+|u|/\chi))$. Throughout the code $u$ and the norm are constant. The reference has $H_0$ eigenvalue 1. The vector has $H_0$ expectation $\omega-2gh$. Subtracting the pure reference energy gives

$$
\mathcal H-\mathcal H_{\rm ref}=\Delta p,\qquad
\boxed{\Delta=N(\omega-1-2gh)=-0.354415595714344.}
$$

Summing over the five cells replaces $p$ by the total normalized middle-grade power. The result concerns a difference between preparations. Waiting for the sign change releases no energy.

**Scale ambiguity.** At fixed $g_*$ and different Stage VII parameter $\tau>g_*-1$, replacing $N$ by $\tau\chi g_*/[h(1+\tau-g_*)]$ preserves the clock and sign and changes the energy difference. Moreover, rescaling a dimensionless Hamiltonian and inversely rescaling the unit of time preserves the trajectory. Neither the return nor the gravitational determinant fixes a MeV unit. Following the [Paper XI trial](../../../isobar-contrast/LOADING_SCALE.md), one model energy unit is provisionally $17m_ec^2/4$. The corresponding maximum binding contribution is $-C_{\rm XI}\Delta=0.76970048945$ MeV per normalized record. This is a conditional conversion, with no numerical fit to masses.

## 6 · Nuclear challenge

For even nuclei take $p=Z_{\rm nuc}/2$, $q=N_{\rm nuc}/2$ as pair counts in this section. Use the same 64-address prefix $f_k$ as Test 81. For each sign, normalize $\Pi(f_p\pm f_q)$ and measure its middle-grade fraction $b_{pq}$. Assign zero to empty projected inputs by convention. Add $-C_{\rm XI}\Delta b_{pq}$ to the inherited Test 02 binding, then evaluate the same six-neighbor observable as [Test 13](../test-13-mixed-asymmetry/). This mapping from a nuclide to a state is an exploratory choice.

| Mean absolute error, MeV | 357 transfer | 303 matched subset |
|---|---:|---:|
| Test 02 baseline | 0.233229 | 0.224616 |
| Aligned prefixes | 0.233212 | 0.224276 |
| Opposed prefixes | 0.237737 | 0.230550 |
| Earlier constant sharing | **0.219251** | **0.213430** |

The aligned change on 357 cases is only about 17 eV, with RMS error increasing from 0.43912 to 0.43938 MeV. The errors use [AME2020 central values](../data/SOURCES.md) on a previously explored sample with overlapping stencils. No statistically significant improvement is claimed.

**Can retuning the scale rescue these two shapes?** For fixed corrections $x_i$ and residuals $y_i$, the sum of $|y_i-a x_i|$ is convex piecewise linear. Checking its knots $y_i/x_i$ gives a lower bound attained by a free real scale including either sign. The 357-case floors are 0.233210 and 0.233149 MeV respectively. Both exceed the earlier 0.219251. This diagnostic uses the observations only to assess the entire scale family. The fixed predictions use the coefficient above.

Both prescriptions are symmetric in $p,q$. The six-point stencil is antisymmetric under exchange, so the correction vanishes at every $p=q$, including Be-8, C-12 and O-16. A separate charge-dependent contribution would have to account for the residual asymmetry.

### Independent alpha balance check

For aligned prefixes let $b_k=b_{kk}$. Direct integer Walsh sums give $b_1=4/21$, $b_2=36/61$ and $b_4=4/5$. With a common conversion and any background linear in alpha count, extra binding above separated alphas is proportional to $b_k-k b_1$. The coefficients for Be-8 and O-16 are both positive. The evaluated balances have opposite signs.

| Nucleus | Echo term alone, MeV | AME2020 binding above separated alphas, MeV |
|---|---:|---:|
| Be-8 | +0.161030 | −0.091840 |
| C-12 | +0.152530 | +7.274748 |
| O-16 | +0.029322 | +14.436666 |

For oxygen the coefficient is $4/105$. This excludes this fraction alone plus a linear background as the entire alpha binding mechanism for any common scale. It leaves open a smaller correction to a separately derived nonlinear bulk term. The alpha balance uses atomic mass excess differences, distinct from the six-neighbor statistic.

**Conclusion.** The existing dynamics support the encoded relative sign and a calculable energy contrast. A physical encoding must still select the sectors and determine the amplitude associated with each nuclear state. The next discriminating test is to derive separate charge and mass responses in the chamber and check the symmetry prediction before evaluating another overall conversion factor.

## Reproduction

Use Python 3.12 with NumPy, SciPy and SymPy. From this directory run

~~~sh
OPENBLAS_NUM_THREADS=1 python -B -m unittest -v
OPENBLAS_NUM_THREADS=1 python -B algebra.py
OPENBLAS_NUM_THREADS=1 python -B experiment.py
~~~

The tests import Test 81 and the original Stage VII graph. The experiment writes results.json, responses.csv, sensitivity.csv and alpha.csv. The signs and maximum errors depend on numerical precision in unstable trials. No additional bonds or fitted mass coefficients are used.
