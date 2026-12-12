# A nonspatial replacement for the five dark-mode hops

This test removes all 48 direct cross-tile hoppings, keeps both native chamber Hamiltonians and the original four central Origin couplings, and adds a proposed pair-sensitive Origin. The new interaction is specified as a finite Hermitian model. Its spectrum and transfer can be solved exactly. [Native face-pair analysis](README.md)

## The required transfer and minimum Origin dimension

In the native one-chamber model the \(E\) doublet and \(T_1\) triplet share eigenvalue \(+1\). Work in a frame with that eigenvalue subtracted. Let \(D\) be the five-dimensional subspace of each chamber, and let \(\tau_D=\operatorname{diag}(1,1,-1,-1,-1)\) denote face-pair reversal in an orthonormal basis of \(D\). The direct cross-tile block on this subspace is \(-\tau_D\). For each reversal sign \(\sigma=\pm1\), the direct benchmark on the two chamber amplitudes is

$$H^{\rm direct}_\sigma=\begin{pmatrix}0&-\sigma\\-\sigma&0\end{pmatrix}.$$

Its chamber-parity eigenvectors \((a,b)=(1,p)/\sqrt2\) have frequencies \(-\sigma p\), where \(p=\pm1\). At \(t=\pi/2\) it sends an excitation in TetA to TetB with amplitude \(i\sigma\). The original four central Origin coordinates have zero coupling to \(D\).

If a replacement keeps the ten chamber coordinates in \(D_A\oplus D_B\) at their original local frequency and has only \(m<10\) new linear Origin directions, its contact from this subspace to the Origin has a kernel of dimension at least \(10-m\). Every vector in that kernel remains a chamber eigenvector at relative frequency zero. Hence such a model cannot reproduce the full nonzero splitting of all ten chamber modes. Ten directions are necessary under these hypotheses. One shared Origin mode for each of the five profiles would leave five chamber combinations pinned.

## A paired-frequency Origin

For each angular profile introduce two Origin amplitudes \(o_+,o_-\) at relative frequencies \(+\Delta,-\Delta\), with \(\Delta>1\). Couple TetA with equal strength \(g\) to both. Couple TetB with strength \(\sigma g\) to \(o_+\) and \(-\sigma g\) to \(o_-\). In the order \((a,b,o_+,o_-)\),

$$
H_\sigma=
\begin{pmatrix}0&0&g&g\\0&0&\sigma g&-\sigma g\\
g&\sigma g&\Delta&0\\g&-\sigma g&0&-\Delta\end{pmatrix}.
$$

The signs use the face-pair reversal that distinguishes the even \(E\) and odd \(T_1\) sectors in \(f(4,s)=1+10(1+s)+6(1-s)\). The paired frequencies are a model choice. The polynomial supplies the parity labels.

The chamber combination \((a+\sigma b)/\sqrt2\) couples only to \(o_+\), and \((a-\sigma b)/\sqrt2\) couples only to \(o_-\). Each two-dimensional block has off-diagonal entry \(\sqrt2g\). With the single shared relation \(2g^2=\Delta+1\), the frequencies of the positive-detuning block are \(-1,\Delta+1\). Those of the negative-detuning block are \(+1,-(\Delta+1)\). The two low poles agree exactly with the direct benchmark, including which chamber parity carries each pole. This calibrates the proposed vertex against the inherited dimensionless hopping magnitude with one common relation for all five modes.

Eliminating the Origin at probe frequency \(\nu\) gives the chamber response

$$
\Sigma_\sigma(\nu)=\frac{2g^2}{\nu^2-\Delta^2}
\begin{pmatrix}\nu&\sigma\Delta\\\sigma\Delta&\nu\end{pmatrix}.
$$

The diagonal shift cancels at the common chamber frequency \(\nu=0\), while the off-diagonal response has the inherited parity sign. The zero-frequency magnitude is \((\Delta+1)/\Delta\). The exact spectral match occurs at the dynamical poles \(\nu=\pm1\).

## Exchange and the short-time signature

Let \(w=(\Delta+1)/(\Delta+2)\) be the chamber weight of each low pole. Starting with \(a=1\) and \(b=o_+=o_-=0\), the amplitudes are

$$
\begin{aligned}
a(t)&=w\cos t+(1-w)\cos[(\Delta+1)t],\\
b(t)&=i\sigma\big[w\sin t-(1-w)\sin[(\Delta+1)t]\big].
\end{aligned}
$$

The total Origin occupation is \(4w(1-w)\sin^2[(\Delta+2)t/2]\). For \(\Delta=4k-2\), \(k=1,2,\ldots\), the high and low phases agree at \(t=\pi/2\), so the five-mode transfer is \(i\tau_D\) and the Origin is empty again. For any \(\Delta>1\) with the same pole tuning, the chamber transfer probability at this time is at least \((\Delta/(\Delta+2))^2\). The peak Origin occupation is \(4(\Delta+1)/(\Delta+2)^2\). Large detuning brings the exchange close to the direct benchmark even without exact phase alignment.

The direct transition amplitude starts at order \(t\). In the proposed Origin model \(H_{ba}=0\) and \((H^2)_{ba}=0\) because the opposite signs cancel the two second-order paths. The first surviving moment is \((H^3)_{ba}=2\sigma g^2\Delta\), giving

$$b(t)=\frac{i\,\sigma\Delta(\Delta+1)}6t^3+O(t^5).$$

This predicts an onset probability proportional to \(t^6\) instead of \(t^2\), even when the low poles and final exchange agree. The time coordinate is the native model's dimensionless time.

## Embedded check and physical target

The verifier embeds the ten added directions alongside the two sixteen-tile chambers and the unchanged four original Origin coordinates. It removes the entire direct A–B block and evolves each of the five dark modes. With only the original port, all five stay in TetA.

| Detuning \(\Delta\) | TetB occupation at \(t=\pi/2\) | Peak Origin occupation |
| ---: | ---: | ---: |
| 2 | 1.000000 | 75.00% |
| 18 | 1.000000 | 19.00% |
| 98 | 1.000000 | 3.96% |

The construction establishes that a nonspatial, parity-sensitive mediator can replace the inherited shortcut on these five channels. The physical question is whether the native flywheel and its registered phase/current response supply the paired \(E\) and \(T_1\) directions with the required residues. Deriving that response would determine which parameters can enter a radial and valence spectrum.

Both angular sectors have the same pole set in this model. Reversing \(\sigma\) changes the chamber parity of the lower pole and the transfer phase. Distinct \(d\) and \(f\) shell energies would require further sector or radial dependence in the chamber or Origin response.

With NumPy, SciPy and SymPy installed, reproduce the exact block checks and embedded numerical tests with

~~~sh
python verify_mediated_exchange.py
~~~
