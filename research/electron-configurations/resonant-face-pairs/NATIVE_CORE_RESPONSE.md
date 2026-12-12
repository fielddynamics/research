# Native core-current geometry and winding-driven exchange

The previous [paired-frequency test](MEDIATED_EXCHANGE.md) gave a conditional mediator with ten added Origin directions. Here the test is different. Keep the existing nonlinear Stage VII generator and ask what the octahedral core and its already published winding branch contribute to the five angular modes. Stage VII is the registered-overlap candidate, while the angular modes below come from the independently reconstructed Stage IX tile geometry. [Stage VII source](../../hadamard-null-cone-vortex-flywheel/closure-audit/stage_vii.py) · [Current reconstruction](../../../proofs/flywheel-tetrad-geometry/)

## The five angular modes are the five balanced core-current patterns

Label an oriented core bond \(i\to j\) by the same ordered pair as an off-axis Triforce tile. A balanced core current is a \(4\times4\) real array \(I\) with

$$I_{ii}=0,\qquad I\mathbf1=0,\qquad I^\mathsf{T}\mathbf1=0.$$

The dual graph of the octahedron has twelve edges and eight vertices and is connected. Its incidence matrix thus gives \(12-8+1=5\) independent balanced currents. Evaluate the five native dark angular modes on the tiles as in the [face-pair analysis](README.md). All five evaluation arrays have zero diagonal and zero row and column sums. Since they are independent, their span is **exactly this current space under the ordered-pair identification**.

| Angular sector | Current array | Physical current parity under chamber inversion |
| --- | --- | --- |
| \(d\) doublet, \(E\) | Symmetric, \(I^\mathsf{T}=I\) | Odd |
| \(f\) triplet, \(T_1\) | Antisymmetric, \(I^\mathsf{T}=-I\) | Even |

The distinction between the columns matters. Face-pair reversal is \(\tau I=I^\mathsf{T}\), whereas chamber inversion reverses the orientation of a physical current and acts as \(-I^\mathsf{T}\). Also, the identification is of pattern spaces. An angular-amplitude record on outer tiles is not itself a measurement of physical current on inner bonds.

## The circular flywheel gives the same cubic harmonic as AQUAL

Let \(n_i\) be the four tetrahedron sign directions. Let \(u,v\) be orthonormal real polarization vectors, \(h=u\times v\) the unit winding axis, and \(q_i=n_i\cdot(u+iv)/\sqrt2\) the circular read. The imaginary part of \(\bar q_iq_j\) is

$$\operatorname{Im}(\bar q_iq_j)=\frac12(n_i\times n_j)\cdot h.$$

This is the \(T_1\) phase wedge used by the existing collective-current identity. The real part is \(n_i^\mathsf{T}(I_3-hh^\mathsf{T})n_j/2\). Project its off-diagonal entries onto the symmetric balanced \(E\) sector. The three edge matchings consist of the pairs agreeing in coordinate \(k\) and disagreeing in the other two. Averaging the two unoriented entries in one matching gives \(-h_k^2\). Removing their common mean gives

$$E_k=\frac13-h_k^2.$$

The \(E\) read is zero for a body-diagonal winding axis and maximal in norm for a coordinate axis. Its squared Frobenius norm is

$$\|E\|_F^2=4\left(\sum_k h_k^4-\frac13\right)
=4H_4(h)+\frac{16}{15},\qquad H_4(h)=\sum_k h_k^4-\frac35.$$

Thus the same cubic harmonic that appears in the [nonlinear AQUAL calculation](../../aqual/tetrahedral-mode-conversion/) measures the anisotropy of the real flywheel pair record. The phase wedge has squared Frobenius norm \(8\) for every unit \(h\). The normalized \(E\) record measures how the winding sits relative to the cubic axes, while the signed \(T_1\) record carries its circulation direction. In the published common circular ansatz the actual core current uses the antisymmetric phase wedge; the symmetric computation here gives a coherence record.

## Exact Stage VII dynamics on the five channels

The stored Stage VII model uses

$$i\dot p=(H_0+G(\xi)V)p,\qquad \xi=\tfrac12p^\dagger Vp.$$

The verifier evaluates the Stage IX angular modes on each chamber's Stage VII off-diagonal tile labels and sets the inner and Origin amplitudes to zero. Let \(D\) denote their five-dimensional span on one chamber. The inherited matrices obey the following exact restrictions on \(D_A\oplus D_B\):

$$
H_0=I_{10},\qquad V=-\frac12
\begin{pmatrix}0&\tau_D\\\tau_D&0\end{pmatrix},
\qquad \tau_D=\operatorname{diag}(1,1,-1,-1,-1).
$$

For example, the same-row outer hopping gives \(-\sum_{k\ne i,j}I_{ik}=I_{ij}\). Coupling into the inner records vanishes by the zero row and column sums. The inherited registered outer overlap transposes the pair and carries the factor \(-1/2\). Thus \(\xi_D=-\operatorname{Re}(a^\dagger\tau_D b)/2\) is conserved on this subspace even if the common gain is time dependent.

If \(b=0\) initially and the winding background is absent, \(\xi_D=0\), \(G(0)=0\), and all five modes stay in TetA. A frequency match does not start the exchange in this overlap-only law. A seed \(b=\epsilon e^{i\varphi}\tau_D a\) instead gives \(\xi_D=-\epsilon\|a\|^2\cos\varphi/2\). A quadrature seed leaves it zero, and for a small in-phase seed the exchange time grows as \(1/\epsilon\).

The published Stage VII circular winding state \(p_{\mathrm w}\) at gain \(g=1\) has \(\xi_{\mathrm w}=59/308\) and stationary frequency \(11/10\) in the inherited model units. The verifier constructs that state algebraically and checks it against the existing branch implementation. Its support is orthogonal to \(D_A\oplus D_B\). Both \(H_0\) and \(V\) are Hermitian, so their complement is also invariant and the total read is \(\xi_{\mathrm w}+\xi_D\). Add any one-sided excitation in \(D_A\) to the winding state. Its read remains \(\xi_D=0\), so the winding background and gain stay exactly as they were. With \(\kappa=g/2\), the added excitation obeys

$$
a(t)=e^{-it}\cos(\kappa t)a(0),\qquad
b(t)=i e^{-it}\sin(\kappa t)\tau_D a(0).
$$

At \(g=1\) all five modes therefore exchange completely at \(t=\pi\). The result is exact in the inherited nonlinear model, with the background occupying both chambers. It uses the existing overlap operator as the interchamber response, and no extra oscillator was placed at the Origin. The full 33-amplitude integrations confirm the transfer for coordinate-axis and body-diagonal winding at the same gain. Only the added modes are counted in the transfer percentage.

## What distinguishes the two mechanisms

The winding-driven exchange starts with amplitude proportional to \(t\), so the transferred occupation starts as \(t^2\). The previous [paired-frequency Origin](MEDIATED_EXCHANGE.md) starts as \(t^6\) in occupation, and its transfer can begin with an unoccupied Origin and no winding background. Thus the existing nonlinear overlap supplies a native **background-driven exchange**. It does not generate the explicit paired Origin poles in that separate construction.

The native scalar gain sends both angular sectors through with the same frequency splitting at fixed winding occupation. The axis and body-diagonal preparations have different \(E\) records and the same transfer. This gives a direct test for a richer vertex: compare the two preparations at fixed gain and measure the \(E\) and \(T_1\) responses separately. A vertex derived from the full phase pair record can be tested for the additional cubic direction dependence suggested by \(H_4\). Deriving that dependence, its coupling to the electron Hamiltonian, and its radial spectrum is the remaining route toward valence energies.

## Reproduction

With NumPy, SciPy and SymPy installed, run

~~~sh
python verify_native_core.py
~~~

The verifier checks the current-space identification, circular read, restricted matrices and winding carrier symbolically. It also integrates the full Stage VII equations for each of the five modes in the empty and winding-background cases.
