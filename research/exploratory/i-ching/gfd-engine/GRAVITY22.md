# What energy pattern accompanies a directed loop?

**Reversing the observed winding separates two angular patterns of energy.** The handed difference has zero monopole and dipole. Its first allowed spatial moment is a quadrupole. The unsigned parity comparison permits an axial dipole. Neither creates extra total energy. This is a statement about the finite model and the selected preparations.

## Orientation and magnitude

At time 8.25 on the aligned 17-cell lattice, classify the sixteen launches by the four directed currents on the central square $1\to107\to20\to126\to1$. All four currents have the same sign for each odd word. The even words have zero circulation sum. Label the two directions $+1$ and $-1$, with zero for no directed loop. Write $\sigma_j=(-1)^{b_j}$, numbering bits from the right, starting at zero. The labels at this time obey

$$
s=\frac{\sigma_0\sigma_3-\sigma_1\sigma_2}{2},
\qquad |s|=\frac{1-\sigma_0\sigma_1\sigma_2\sigma_3}{2}.
$$

Thus the sign uses a difference of two pair correlations. Its absolute value is the four-bit parity read. Keep these labels fixed for all later measurements, even if the loop changes. There are four words of each handedness, and eight with zero label.

Use the [Study 21 energy](GRAVITY21.md) $E_i(w,t)$, with half of each bond assigned to each endpoint. Define two differences of means

$$
D_i=\sum_w s(w)E_i(w,t)/4,\qquad
P_i=\sum_w (2|s(w)|-1) E_i(w,t)/8.
$$

$D$ compares positive and negative winding groups. $P$ compares odd and even groups. Both sum to zero because all words start with equal energy and conserve it. These contrasts leave the common launch energy undetermined as a candidate gravitational source.

## A quadrupole fixed by the lattice

The within-pair swap $S$ sends $(x,y,z)$ to $(x,-z,-y)$. The branch swap $U$ sends it to $(x,z,y)$. The aligned I Ching and Yang Hui launch transforms under each reflection by a word permutation and a common minus sign. The sign cancels from energy. Both permutations reverse $s$ and preserve $|s|$. Consequently $D$ changes sign under each spatial reflection and $P$ is unchanged.

Every site fixed by either reflection has $D_i=0$, including the center, the four nearest cells and clock site 13. The entire 17-site pattern has just two free values $a=D_6$, $b=D_{11}$. In lattice coordinates

$$
D_i=\frac{z_i^2-y_i^2}{4}
\begin{cases}
a & x_i>0,\\
b & x_i\le 0.
\end{cases}
$$

Here $z_i$ is the spatial coordinate. The discrete Fourier transform with kernel $\exp(-i k\cdot x)$ is exactly

$$
\widehat D(k)=2(a e^{-2ik_x}+b e^{2ik_x})(\cos 2k_z-\cos 2k_y).
$$

The constant and linear terms vanish. The quadrupole difference $Q=\sum_i(y_i^2-z_i^2)D_i=-16(a+b)$ need not vanish. By contrast the dipole of $P$ can point along $x$ and its corresponding quadrupole difference is zero. The same symmetry restrictions apply to the instantaneous energy flux into each site. We compute $\dot Q$ from these fluxes and audit local continuity against the equations of motion.

| Time | Handed $Q$ | Handed $\dot Q$ | Parity dipole $\sum_i x_i P_i$ | Parity center $P_0$ |
|---|---:|---:|---:|---:|
| 8.25 | −0.00480350 | +0.04387988 | +0.00002417 | +0.00003284 |
| 10 | +0.02074075 | +0.02181550 | +0.00001035 | −0.00001823 |
| 12 | −0.00766468 | −0.02001639 | −0.00015227 | −0.00011956 |

## Distinguishing interference from a source

With the contact force disabled the matrix exponential gives the same direction labels at 8.25 and $Q=-0.04938987$. The summed absolute parity energy difference falls below $10^{-10}$. This follows from the degree of the read. In linear evolution a quadratic energy can contain products of two source signs, including the terms in $s$. Its projection on the product of all four signs vanishes identically.

A central loop can therefore accompany an anisotropic energy pattern even by linear interference. The group comparison does not establish that the loop caused the pattern. A [clock](CLOCK22.md) at site 13 that respects $S$, including the signed shell or the mean over the twelve marks, also has exactly zero handed mean difference. An individual oriented mark can distinguish reflections. This test supplies neither a universal clock response nor a force law. The finite Fourier expression describes a source contrast and cannot by itself establish or rule out a long-range propagator.

Run **OPENBLAS_NUM_THREADS=1 python -B gravity22.py** to reproduce the direction labels, energy and flux moments, Fourier checks and linear control.
