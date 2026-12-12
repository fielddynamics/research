# A directional throat from the winding coherence

The [native scalar-gain model](NATIVE_CORE_RESPONSE.md) transfers the five angular modes equally for cube-axis and body-diagonal winding. This calculation tests a directional contact using the real face-pair coherence of that same winding state. It leaves the two chamber Hamiltonians and the ordinary four Origin coordinates fixed. The new read enters the [paired-frequency Origin model](MEDIATED_EXCHANGE.md) at both chamber contacts. The entire direct cross-tile block is zero.

## Deriving the contact weights

Let \(h\) be the unit winding axis and let \(u,v\) be its orthonormal transverse directions with \(u\times v=h\). The circular face read is \(q_i=n_i\cdot(u+iv)/\sqrt2\), where \(n_i\) are the four tetrahedral sign vectors. The real part of the face-pair record is

$$
\operatorname{Re}(\bar q_iq_j)=\frac12 n_i^\mathsf{T}(I-hh^\mathsf{T})n_j.
$$

The off-diagonal face pairs form three matchings of the four labels. Matching \(k\) consists of pairs whose two sign vectors agree in coordinate \(k\). Averaging the two real coherence values in matching \(k\) gives \(-h_k^2\). Use the negative of this average as the contact weight and divide by its mean over the three matchings. This contact rule is the modeling premise. Its normalization is fixed by \(\sum_k h_k^2=1\), so

$$m_k=3h_k^2,\qquad \frac{m_1+m_2+m_3}{3}=1.$$

There is no adjustable angular coefficient. A body-diagonal winding gives \((m_1,m_2,m_3)=(1,1,1)\) and recovers the previous uniform contact. A cube-axis winding gives a permutation of \((0,0,3)\).

Multiplication of each ordered-pair amplitude by its matching weight followed by projection onto the balanced current space defines the self-adjoint contact \(Q_h\). It commutes with face-pair reversal \(\tau_D\). Its two angular blocks follow from the same weights.

- In the \(d\)-type doublet, a current array is a triple of matching values with zero sum. Thus \(Q_d\) is the compression of \(\operatorname{diag}(m_k)\) to that plane. Its eigenvalues are \(1-\alpha,1+\alpha\), where \(\alpha^2=\sum_k(m_k-1)^2/6\). The trace is two.
- In the \(f\)-type triplet use the cross-product basis \((n_i\times n_j)\cdot p/2\) with polarization \(p\). A matching of type \(k\) contributes only to the two polarization coordinates perpendicular to \(k\). Thus \(Q_f=\operatorname{diag}((3-m_k)/2)\), with trace three.

The mean contact is one in both angular blocks. A response linear in \(Q_h\) can split individual levels while leaving their two centroids equal. The paired Origin accesses the square of the contact because a signal passes through one contact on entry and the other on exit.

## Eliminating the directional Origin

On each exchange-sign sector \(\sigma\) of \(\tau_D\), retain the earlier mirrored Origin frequencies \(+\Delta,-\Delta\) and baseline relation \(2g^2=\Delta+1\). Replace the uniform contacts \(gI\) by \(gQ_h\). Eliminating the Origin at relative frequency \(\nu\) gives

$$
\Sigma_{\sigma,h}(\nu)=
\frac{2g^2}{\nu^2-\Delta^2}
\begin{pmatrix}
\nu Q_h^2&\sigma\Delta Q_h^2\\
\sigma\Delta Q_h^2&\nu Q_h^2
\end{pmatrix}.
$$

For an eigenvector of \(Q_h\) with eigenvalue \(w\), the chamber parity \(p=\sigma\) couples to the \(+\Delta\) Origin. Its chamber-connected lower pole is

$$
L_\Delta(w)=\frac{\Delta-\sqrt{\Delta^2+4(\Delta+1)w^2}}{2}.
$$

The partner chamber pole is \(-L_\Delta(w)\). A zero contact \(w=0\) leaves its chamber level at zero. The lower-pole comparison uses the \(p=\sigma\) block to track the chamber branch. This remains valid when another parity sector's Origin frequency crosses it. Averaging over both paired chamber branches gives a zero shift by the spectral reflection symmetry, so the group separation reported here refers to the lower branches.

## Exact centroid separation

The three \(f\) weights lie between \(1-\alpha\) and \(1+\alpha\) and have mean one. To see the bound, set \(t_k=m_k-1\); then \(\sum t_k=0\) implies \(t_k^2\leq(2/3)\sum_i t_i^2=4\alpha^2\), and \(w_{f,k}=1-t_k/2\). The \(d\) weights are the two endpoints. For \(\Delta>0\), \(L_\Delta(w)\) is strictly concave. Its chord across these endpoints bounds the function from below. Averaging at the three interior-or-endpoint \(f\) weights gives

$$
\overline L_d \leq \overline L_f.
$$

The inequality is strict when \(\alpha>0\), because three equally weighted samples with mean one cannot all lie at the two distinct endpoints. Thus the lower \(d\) centroid lies below the lower \(f\) centroid for every non-body-diagonal winding in this model. This sign conclusion holds throughout the inherited paired model's range \(\Delta>1\).

The large-detuning limit makes the AQUAL connection explicit. Under \(2g^2=\Delta+1\), \(L_\Delta(w)\to-w^2\). The normalized centroid separation tends to

$$
\overline L_f-\overline L_d
\;\longrightarrow\;
\frac{\sum_k(m_k-1)^2}{12}
=\frac34\left(\sum_k h_k^4-\frac13\right)
=\frac34 H_4(h)+\frac15 .
$$

Here \(H_4(h)=\sum h_k^4-3/5\) is the same cubic angular function generated in the AQUAL study. The separation is zero on a body diagonal and reaches \(1/2\) model units on a cube axis in this limit.

## Python test on the embedded chamber model

Python assembles the weighted contacts in the 46-coordinate generator from the previous study and checks that the twenty-dimensional dark-mode and paired-Origin subspace remains invariant. It compares the full restricted spectrum and parity-tracked lower poles with the formulas above. No atomic data enter the contact, detuning or pole calculation. Detunings 2, 18 and 98 are the earlier benchmarks.

| Detuning | Winding | Lower \(d\) poles | Lower \(f\) poles | Mean \(f\) minus mean \(d\) |
| ---: | --- | --- | --- | ---: |
| 2 | Cube axis | \(-2.605551,0\) | \(-1.783882,-1.783882,0\) | \(0.113521\) |
| 18 | Cube axis | \(-3.529964,0\) | \(-2.124298,-2.124298,0\) | \(0.348784\) |
| 98 | Cube axis | \(-3.886671,0\) | \(-2.222554,-2.222554,0\) | \(0.461633\) |
| All three | Body diagonal | \(-1,-1\) | \(-1,-1,-1\) | \(0\) |

The angular response also admits an inverse check. For known \(\Delta\), an \(f\) lower pole \(-\epsilon\) determines \(w=\sqrt{\epsilon(\epsilon+\Delta)/(\Delta+1)}\) and hence \(h_k^2=1-2w/3\). Python reconstructs the squared direction cosines from the three unordered poles, up to cubic permutations and signs. [Winding-angle spectrum](directional-spectrum.png)

These are dimensionless energies of the proposed throat response. Turning them into atomic level energies requires deriving the contact rule from the native interaction and coupling it to an electron Hamiltonian. The earlier scalar-gain calculation remains the native control.

## Reproduction

With NumPy, SciPy and SymPy installed, run

~~~sh
python verify_directional_throat.py
~~~

To regenerate the figure, install Matplotlib and add `--figure directional-spectrum.png`.
