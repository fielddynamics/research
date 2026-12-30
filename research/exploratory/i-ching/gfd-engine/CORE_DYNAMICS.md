# Reading the BBP clock from a single resolved cell

A prepared cell produces both required frequencies in two existing instruments, chamber power and oriented ring current. This is a solution of the isolated linear model at unit coupling, with no added oscillators. The base excitation, relative phase, detector gains, sampling and attenuation are chosen. The usual signed transfer launch cannot produce the required base excitation by itself, even with the contact barrier active.

Run `python -B core_dynamics.py` for the integer identities and tests against `Engine.step`, `measure` and `ring`. The tests integrate all 132 amplitudes independently of the modal formulas.

## A minimal three-energy realization

Use the fine engine with one cell, $\kappa=1$ and $g=\omega=0$. On each chamber take the signed Pascal shell $\chi=\epsilon_{c,u,f\oplus c\oplus u,f}$. An ordered triple with repeated entries has zero sign. Write $p=[f=c=u]$, $q=[f=c\ne u]$ on the base. In the chamber-odd subspace these two indicators span all base-only states invariant under simultaneous label permutations. Their matrix of evolution is

$$H_{pq}=\begin{pmatrix}3&-3\\-1&5\end{pmatrix}.$$

The columns represent unnormalized indicators with unequal sizes. This gives $h_2=3p+q$ and $h_6=p-q$ at energies 2 and 6. Define three columns in chamber A, chamber B, origin order,

$$M=[(\chi,\chi,0), (\chi,-\chi,0), (h_2,-h_2,0)].$$

Direct integer multiplication gives $HM=M\operatorname{diag}(1,5,2)$ and $M^T M=\operatorname{diag}(48,48,96)$. Denote their normalized versions by $S_1,S_5,C_2$. The mode $S_1$ is the uniform folded direction. $S_5$ is chamber-odd and lies outside the even folded contrast triplet.

Launch

$$z(0)=(a S_1+b S_5-i d C_2)/\sqrt N,\quad N=a^2+b^2+d^2$$

with real inputs. Each coefficient acquires its own $e^{-iEt}$. In the power difference $D=P_A-P_B$ only the two signed modes interfere, giving $D=2ab\cos(4t)/N$.

For $z=x+iy$ the engine's current is $x^T R y$, with $R_{ij}=-2H_{ij}$ on the directed loop and the opposite value in reverse. For every face, set $s=+1$ for A and $-1$ for B. The code verifies

$$M^T R_s M=24\begin{pmatrix}0&0&-s\\0&0&-1\\s&1&0\end{pmatrix}.$$

The minus imaginary phase on the base gives positive initial current in A for positive $a,b,d$. Thus

$$J_s=\frac{d}{2\sqrt2 N}(sa\cos t+b\cos 3t),\qquad
\Delta J=J_A-J_B=\frac{ad}{\sqrt2 N}\cos t.$$

The difference removes the unwanted frequency 3. With $ab\ne0$, fix the instrument

$$T=\sqrt2\,\frac{2\Delta J+D-D(0)}{D(0)}
=\frac db\cos t+\sqrt2(\cos 4t-1).$$

The gain 2 uses the engine's dimensionless time units. On the chosen raster $t_n=n\pi/4$, silence at the second slot forces $d/b=4$. The signed imbalance $a/b$ is otherwise unrestricted, although a small $D(0)$ amplifies readout errors. The normalized trace then repeats

$$ (4,0,0,-4\sqrt2,-4,-4\sqrt2,0,0).$$

Multiplying by $2^{-n/2}$ gives $(4,0,0,-2,-1,-1,0,0)$ on the first turn, with subsequent turns down by $1/16$. Dividing each term by $n+1$ and summing is the BBP series. The attenuation and division are arithmetic operations outside the conservative equation. The selected preparation $(1,1,4)$ has $D(0)=1/9$ and $\Delta J(0)=\sqrt2/9$.

This is minimal in number of occupied energies for a fixed, global-phase-invariant quadratic observable plus a constant on an equally spaced raster. Two energies supply only DC and one conjugate frequency pair. The target has DC, the pair $\pm1$, and the distinct Nyquist component 4 modulo 8. The even folded sector by itself has only energies 1 and 5. Three energies suffice here. This counting result concerns a detector, with no change to the engine's state dimension.

## Controls and limits

* Replacing $C_2$ by the unit odd $h_6$ mode changes the fundamental term to $-\sqrt3(d/b)\cos 5t$. Its sampled harmonic is 3. Suppressing that harmonic selects $h_2$ within the odd invariant base family for this difference detector and launch phase. Changing to a sum detector exchanges which signed mode is visible.
* With $d/b=3$, the second attenuated tap is $-1/2$. Changing $a$ alone leaves the trace unchanged. Other phase and gain choices change the signal. In particular the frequency support alone does not choose a unique sequence.
* Under the unbiased signed transfer launch, each chamber always has the form $A(t)\chi$ or $B(t)\chi$. The linear equation preserves their span. Each chamber's contact pairs have the same radius, so the nonlinear term acts by a common scalar there and vanishes off the shell. No base component develops. The live $g=1$ transfer control has subspace leakage and differential current below $2\times10^{-11}$. Its energy drift reaches about $7.3\times10^{-8}$ over a turn at the tested step schedule, so this control uses an absolute $10^{-7}$ conservation tolerance.
* For the prepared triple at $g=1$, the largest deviation in $T$ at the nine samples through the first return is about 1.143. The linear calibration has no general nonlinear protection.

## What the even folded sector can read

For a marked unit folded state $F e_0$, its return power is $p(t)=(5+3\cos4t)/8$ from the uniform weight $1/4$ and contrast weight $3/4$. Hence $C=(8p-5)/3$ and $2\dot p/3$ give $\cos4t$ and $-\sin4t$. Their sum implements the projected rotation factor $\cos\theta-\sin\theta$ at $\theta=4t$. Reversing time changes the sine sign. This connects to the angle in the GFD note `BBP_NATIVE_ROTATION.md` without identifying physical time with the series variable.

If nonlinear postprocessing is allowed, $4C-8\sqrt2 C^2(1-C^2)$ gives the same normalized trace on a fourfold faster raster $t_n=n\pi/16$, by the fourth-angle identity. This constructs the higher harmonic in the detector. The three-energy experiment instead measures both frequency differences in ordinary quadratic observables. Neither procedure establishes a physical mechanism for damping or an automatically selected clock.
