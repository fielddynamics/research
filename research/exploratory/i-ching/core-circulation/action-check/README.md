# Testing the proposed GFD action

The local quartic fixes an interaction coefficient and opens the symmetric Pascal throat. The same interaction takes an arbitrary Fano state beyond the eight proposed components. The most immediate physical question is whether a transverse photon survives mixing with the other components.

## Model tested

I used the Study 35–36 gate basis and hybrid map. This is a test of the proposed 128-component model, separate from the 134-coordinate surface and six-axis core dynamics. Some displayed formulas were missing in the proposal. For the wave test I took the natural Hermitian first-order implementation in units with Planck's reduced constant equal to one,

\[
 i\dot\Psi=[\theta H_{\rm hyb}(\varphi)+\phi(I_2\otimes I_s)+
 I_2\otimes F(c\,K\cdot\gamma)F^\dagger]\Psi
 +g|\Psi|^2\Psi .
\]

Here the kinetic term is given in momentum space, the Kerr term acts pointwise in position space including the hexagram index, and the columns of F are the eight orthonormal Fano components. The symbol K is odd in momentum. The spatial operator vanishes on the orthogonal complement. The tilt is ϕ, the clock coefficient is φ, and θ is a positive frequency or the mixing angle for one time unit. The wave tests set φ to zero. This tests an unconditional claim about this implementation. A constrained gauge theory, a different spatial extension, a nonuniform background or a tuned clock would need its own analysis.

## 1. A minimal closure result

Define a closed space to be a complex linear subspace containing arbitrary amplitudes on the eight seed components, invariant under the specified operators. It need not be explored by every trajectory. Independent seeds are allowed in both chambers. The linear and cubic parts separate by scaling the input.

| Local operators included | Smallest dimension per register | Both chambers |
|---|---:|---:|
| Eight seed components alone | 8 | 16 |
| Position-space Kerr force | 15 | 30 |
| Kerr and standing hybrid | 36 | 72 |
| Kerr and tilted hybrid, both sine and cosine nonzero | 64 | 128 |

Rotation R fixes 22 dimensions. Exchange E fixes 36 on the whole register and 15 within Fix(R). The latter comprise the constant, seven individually fixed Fano gates and seven symmetric sums of conjugate gates. The scalar is the zero Walsh character, outside projective space.

For a space containing the constant, invariance under the cubic force implies closure under ordinary multiplication. For example, extract the coefficient of the product of two independent complex perturbations and the conjugate constant in the cubic polynomial. The linear variation at the unit constant also gives conjugation closure since it is twice the perturbation plus its conjugate.

Write a normalized projective gate as the sum of its three normalized Walsh characters divided by √3. Labels 2 and 3 denote the two nonbinary elements of the field of four elements. Multiplication in position space gives

\[
 g_{100}g_{011}=\frac{g_{111}+g_{211}+g_{311}}{8\sqrt3},\qquad
 g_{110}g_{101}=\frac{g_{011}+g_{231}+g_{321}}{8\sqrt3}.
\]

The second product reaches the symmetric Pascal pair. Its antisymmetric partner χ is excluded by E for exchange-even input and exchange-equivariant evolution. All seven binary lines supply the seven missing sums. Pointwise multiplication preserves R and E invariance, giving the matching upper bound of 15.

The standing hybrid sends the seven seed gates into seven real exchange-even contrasts up to a phase. Products with those columns span 36 dimensions, exactly Fix(E). With chiral tilt, conjugation separates the two real contrasts in each complex target, and products span 64. The rank certificates in `closure.py` remove normalization factors, compute lower bounds by integer elimination modulo 101 and match the upper bounds from distinct row types. The throat preserves the exchange-even space in the standing case.

## 2. What the Clifford identification requires

The eight components have the correct dimensions by grade, and the proposed sign acts as grade involution there. Ordinary multiplication is commutative. To implement the Clifford product one can **add** the associative rule

\[
 b_p\star b_q=(-1)^{\sum_{i>j}p_i q_j} b_{p\oplus q}.
\]

Left multiplication gives the three spatial Clifford matrices. For real coefficients one can adjoin a time unit t with square +1 and impose \(ta=\alpha_{\rm grade}(a)t\). Then t and the three products \(e_i t\) obey signature (+,−,−,−). This requires a graded chamber swap. With complex amplitudes the algebras are complexified. The scripts verify both sets of anticommutators.

In units with c equal to one, the equation \((\partial_t+D)(E+I_3 B)=\rho-\mathbf j\) packages Maxwell's equations. Adding a dynamical scalar and pseudoscalar on the left adds their time derivatives to the two divergence equations. Gauss constraints require additional structure. An independent pseudoscalar amplitude also need not equal the bilinear electric–magnetic invariant.

## 3. Quartic interaction and parity

With \(V=(g/2)\sum_h|\psi(h)|^4\) and \(\psi=v_0w_0+Tg_{111}+e g_{100}+f g_{011}+\cdots\), the constant character has value 1/8. There are four orderings of the distinct fields in the selected term. The coefficient of \(T^*ef\) before adding its conjugate is

\[
 2g v_0^*\sum_h w_0g_{111}g_{100}g_{011}
 =\frac{g v_0^*}{32\sqrt3}.
\]

All three axes give the same result. The interaction is reversible. Its existence does not specify a steady inflow. Moreover, the difference between the fourth-power sums for \(w_0+g_{100}\) and \(w_0-g_{100}\) is \(1/(4\sqrt3)\). Thus the position-space quartic breaks the proposed internal grade sign, even on the seed space. A parity selection rule for the full action would need a different symmetry or interaction.

On a three-position orbit the pure rotating ansatz has a quartic cross coefficient four times a self coefficient. In a two-mode Hamiltonian projection that energy depends only on the two intensities, so each intensity is conserved. Energetic preference alone does not show dynamical selection. The full model can exchange power with other modes.

Chamber occupancy sums and differences are even and odd observables. For a unit TIME gate initially in A, the hybrid immediately drives a rotating amplitude at rate θ. For zero momentum the TIME occupancy drops to second order in time, including with the local quartic since a single real gate takes a real force and the standing contrast is orthogonal to its R-invariant cube. No electric continuity law follows for the difference. A healing length also requires the actual long-wavelength stiffness and compressibility of an identified mode.

## 4. A transverse wave and condensate test

For a free transverse eigenvector of eigenvalue \(d=\pm c|K|\), the hybrid takes it to a target outside the eight components. At zero background their block and frequencies are

\[
 \begin{pmatrix}d&\theta\\\theta&0\end{pmatrix},\qquad
 \omega_\pm=\tfrac12(d\pm\sqrt{d^2+4\theta^2}).
\]

The transverse branches approach ±θ at zero momentum. For the nonzero background take equal real uniform fields in both chambers with chemical potential \(u=g|v_0|^2/64\). Linearize in the frame rotating at u. Let \(a=\theta\cos\varphi,\ b=\theta\sin\varphi\). In the real basis consisting of the transverse gate and its two orthogonal contrasts, define

\[
 h(d)=\begin{pmatrix}d&-ia&-b\\ia&0&0\\-b&0&0\end{pmatrix},\quad
 M=\begin{pmatrix}h(d)+uI&uI\\-uI&-h(-d)^*-uI\end{pmatrix}.
\]

The star here denotes entrywise conjugation. The characteristic polynomial of this Bogoliubov block is

\[
 \det(\omega I-M)=\omega^2(\omega^2-d\omega-\theta^2)^2
 -4b^2u^2(\omega^2+a^2).
\]

For the standing hybrid the zero pair is a decoupled contrast with no transverse gate weight. For nonzero a, b and u even the constant term is nonzero. This rules out an exact gapless transverse Maxwell branch in this implementation for these backgrounds. It does not rule out other sectors or emergent dynamics under a different action.

At pure imposed chirality and K zero, put \(x=(\omega/\theta)^2\). The two lower real roots meet at the maximum on [0,1] of

\[
 (u/\theta)^2=\frac{x(1-x)^2}{2(x+1/2)}.
\]

The maximum occurs at x = 1/4, giving **u/θ = √(3/32)** for positive u. Above it, complex frequencies produce exponential growth. This is a local instability in a specified transverse block. It says nothing by itself about saturation, handedness selection, winding, or a spatial sink. Another mode could destabilize earlier.

![Transverse instability at zero wave number](threshold.png)

## 5. What the determinant measures

For the isolated linear cell the checks recover \(\cos^{21}\theta\,e^{-i\phi(17+4s)}\) for both tested tilts. With θ = 0.8 and φ = 0, turning on the spatial symbol changes the modulus from 0.000505883 at c|K| = 0 to 0.000268474 at c|K| = 1. Nonlinear evolution has no single state-independent transfer matrix.

A one-loop action uses the fluctuation operator with its conjugate blocks, frequency and momentum dependence, specified measure and regularization. The isolated hybrid has 40 positive, 40 negative and 48 zero eigenvalues. Its 21 projected gates do not constitute an identified fast spectral band. Even taking the logarithm of a return probability of α²¹ would give 21 log α. A curvature coupling would require deriving how the fluctuations depend on a metric or tetrad and extracting the derivative expansion. Neither the Newton constant nor the electromagnetic coupling follows from this calculation.

## Reproduce

Use Python 3.10 or newer with NumPy and SciPy. Matplotlib is optional for regenerating the plot. Run from the core-circulation directory.

```sh
export PYTHONPATH="$PWD/../gfd-engine"
export OPENBLAS_NUM_THREADS=1
python -B action-check/closure.py
python -B action-check/bands.py
python -B action-check/condensate.py
(cd action-check && python -B plot.py)
```

The text files contain the captured outputs. The engine files are the import dependencies of the tests. The full simulation and historical studies are outside this archive.
