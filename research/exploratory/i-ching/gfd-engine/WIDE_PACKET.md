# Do wide probes share an acceleration?

**In a weak, slowly varying signed background, three isolated probe bands predict different responses even as the packets become arbitrarily broad.** Two bands with positive curvature disagree by about 43%. A negative-curvature band responds in the opposite direction. The calculation uses the native dispersion and assumes a weak gradient as a diagnostic. The exact periodic preparation itself has no gradient.

## Native band shifts

Take the [stationary signed Yang Hui wave](METRIC_TEST.md) as a local reference. For small positive tile amplitude $a$, its four chamber coefficients are $(a,b,-b,-a)$ with

$$
b/a\longrightarrow t=(\sqrt{37}-1)/6,\qquad
\mu\longrightarrow 7/3-2t.
$$

Let $E_j(k)$ and $v_j(k)$ be the eigenvalue and normalized eigenvector of the vacuum Bloch matrix along the first Cartesian axis. The index $j$ starts at zero in increasing energy order. Consider a simple band separated also from the conjugate branches at the limiting carrier frequency. Its laboratory frequency is

$$
\mathcal E_j(k,a)=E_j(k)+a F_j(k)+O(a^2),\qquad
F_j(k)=v_j^\dagger W v_j .
$$

On each complementary pair in the signed 24-word set the derivative $W$ equals

$$
W_p=\frac{s_p}{4}
\begin{pmatrix}5&-1\\-1&5\end{pmatrix},
\qquad (s_{A_0},s_{B_0},s_{A_1},s_{B_1})=(1,t,t,1).
$$

It is zero elsewhere. The diagonal contact factor contributes $s_p I$ and the radius derivative adds a contrast term. At vacuum the particle eigenvector has zero conjugate component, so cross-block terms first affect the frequency at higher order. The rotating-frame subtraction of $\mu$ cancels on returning to laboratory frequency.

## Testing a common gradient

Suppose the local amplitude has a small slope $a_x$ along the propagation axis. Hold this profile fixed for the instantaneous ray calculation. In the adiabatic one-band approximation $\dot x=\partial_k\mathcal E_j$ and $\dot k=-\partial_x\mathcal E_j$. Differentiating once gives the dilute limiting coefficient

$$
\lim_{a\to0^+}\frac{\ddot x}{a_x}
=E_j' F_j'-E_j''F_j .
$$

Take the linear response in slope before the dilute limit. The background must vary little within the packet, whose spatial width in turn must exceed a lattice spacing. The width of the imposed profile therefore grows faster than the packet width. This is the local ray approximation to a frozen modulation. It omits evolution of the modulated source, possible interband transitions and long-time instability. For the exactly uniform wave, $\dot k=0$ in every band.

At zero momentum all three group velocities vanish and the coefficient simplifies to $-E_j''F_j$. Isotropy of the quadratic term follows from tetrahedral symmetry.

| Band | Energy | Curvature $E_j''$ | Shift $F_j$ | Acceleration per slope |
|---:|---:|---:|---:|---:|
| 0 | −9.652515 | 0.200249 | 0.408724 | −0.0818463 |
| 60 | 0.017501 | 0.158809 | 0.738119 | −0.1172200 |
| 86 | 1.305746 | −0.399957 | 1.366496 | +0.5465400 |

## Width and velocity controls

Use longitudinal Gaussian momentum weights centered at zero with transverse width taken to infinity in space. Time reversal makes the average initial velocities equal to zero. The table averages the full ray coefficient over the sampled momenta, including the $E_j' F_j'$ term.

| RMS wave number | Band 0 | Band 60 | Band 86 |
|---:|---:|---:|---:|
| 0.01000 | −0.0818448 | −0.1171828 | +0.5458457 |
| 0.00500 | −0.0818459 | −0.1172107 | +0.5463657 |
| 0.00250 | −0.0818462 | −0.1172177 | +0.5464964 |
| 0.00125 | −0.0818463 | −0.1172194 | +0.5465291 |

Halving the width in momentum reduces the largest deviation from the zero-width prediction by approximately four. Matching a nonzero group velocity of 0.0005 independently in each band gives momenta 0.002497, 0.003148 and −0.001250. The coefficients become −0.0818462, −0.1172163 and +0.5465291. The sign difference survives motion. These results concern coupling to this particular signed amplitude. They leave open a different collective observable or an effective law within a single band.

## Reproduce

Run **OPENBLAS_NUM_THREADS=1 python -B wide_packet.py**. The script differentiates the full 264-dimensional Bloch eigenproblem, checks contact shifts by one-sided frequency differences on the 528-dimensional linearized system, and checks curvature along the normalized direction $(1,2,3)$. Ten- and fourteen-node Gaussian quadratures agree to within $10^{-7}$ in the reported response coefficients. All sampled direct and conjugate gaps exceed 0.005. The function **metadata()** returns the plotted values.
