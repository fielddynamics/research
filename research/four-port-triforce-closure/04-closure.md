# Reflected tips and the Singer cycle

**Gravity Field Dynamics · Calculation note for Chapters 5, 6 and 10**

## 1. Which obstruction does reflection remove?

Use central-first order, with zero central in each tensor factor. Returning the uncovered fraction to the same lateral tile gives
$$
 F=W+\tfrac49\operatorname{diag}(0,1,1,1)
 =\tfrac19\begin{pmatrix}6&1&1&1\\1&4&2&2\\1&2&4&2\\1&2&2&4\end{pmatrix}.
$$
The row sums and column sums are one. The constant, $d=(3,-1,-1,-1)^T$ and the two lateral zero-sum modes have eigenvalues $1,5/9,2/9,2/9$. Hence the projected local intensity ratio becomes $25/4$ for a real, in-phase amplitude model. The earlier ratio 4 used mean removal with discarded tips. Conservation of the sum of amplitudes does not imply conservation of their squared norm. Returning area as amplitude with unit reflection and zero phase is a modelling choice.

For $I_{16}\otimes F$ the six invariant prefix modes are fixed and the cross-block transfer has rank zero. This closes the 21 contrasts. Five coarse contrasts have eigenvalue one. Strict contraction on all contrasts requires the three-level extension in this comparison.

### Tensor check

Under a simultaneous third-turn, the two bright modes have charge zero and the two dark modes have charges $+1,-1$ modulo three. Keep products whose charges sum to zero. The following entries give **729 times the eigenvalues**, with multiplicities in parentheses.

| Dark factors | Dimension | Raw tensor | Reflected tensor |
|:--|--:|:--|:--|
| 0 | 8 | 343 (1), 147 (3), 63 (3), 27 (1) | 729 (1), 405 (3), 225 (3), 125 (1) |
| 1 | 0 | none | none |
| 2 | 12 | 28 (6), 12 (6) | 36 (6), 20 (6) |
| 3 | 2 | $-8$ (2) | 8 (2) |

For two dark factors there are three choices of bright location, two orders of the opposite charges and two bright eigenvectors. For three dark factors only the two equal-charge triples survive. The reflected tensor is positive definite with a unique unit eigenvalue. These counts agree with direct restriction to 22 dimensions.

**Coordinate convention.** The chapter's last central digit is $c=a$. The change $c\mapsto c+a$ identifies that bond with a central-zero bond. To preserve the same dynamics, conjugate the switch as well. The three-level product is an additional hypothesis. No three-level physical interface follows just from the one-face area calculation.


# 2. The order-seven obstruction and its repair

In the monograph a station is a projective frequency $[v]=\{v,\omega v,\omega^2v\}$ for $v\ne0$. Thus scalar multiplication $g=\omega I$ acts as the identity on stations. It also acts as the identity on the entire invariant space by definition.

The stabilizer of a nonzero vector in $\mathrm{GL}(3,2)$ has order 24 and is isomorphic to $S_4$. Its index is seven, so any element outside it completes the group. A shear that fixes the chosen vector remains inside. This argument requires a specified embedding of the tetrahedral group. Furthermore binary matrices preserve the seven binary projective points inside the 21 points over $\mathbb F_4$. Adding scalar multiplication cannot break that invariant subset.

### An explicit replacement

Let $B(a,b,c)=(c,a+c,b)$, the binary companion for $x^3+x+1$. Set
$$
 H=B+\omega I,\qquad H(a,b,c)=(c+\omega a,a+c+\omega b,b+\omega c).
$$
Here the plus denotes field addition of outputs. Multiplying the two maps instead gives three seven-cycles. The sum has one 21-cycle on projective frequencies.

**Proof.** Reduce powers using $B^3=B+I$ and $\omega^2=1+\omega$. This gives
$$
 H^3=\omega B+\omega B^2,\quad H^7=B+\omega^2 B^2,\quad H^{21}=\omega I.
$$
Neither the third nor the seventh power sends $(1,0,0)$ to a multiple of itself. This excludes all proper divisors of 21. Hence the orbit exhausts the stations. The original map has order 63. The construction exhibits a sufficient operation and leaves gate minimality open. The switch in the calculations below is the monograph's $L(a,b,c)=(\omega c,a+c,b+c)$, whose ordering fixes the station labels.

### A further test of reflection

In the single-digit Walsh basis, the contrast block of $F$ is $(2I_3+\mathbf1\mathbf1^T)/9$. Its diagonal entries are $1/3$, and its off-diagonal entries are $1/9$. Thus the mean decouples while contrasts can still mix. For the Chapter 6 switch $C$, the computed traces of $CT$ on contrasts are $1/3$ for the last-digit operator and $37/243$ for the tensor. A weighted single 21-cycle has trace zero. Both reflected operators also fail the scalar 21-step return test, even with the middle grade negated. The next section separates their Green functions from the diagonal model.


# 3. Exact Green function and signed response

Write $A=CJ$ on the 21 unit station vectors, $Ce_i=e_{i+1}$ modulo 21. Put $Je_i=w_i e_i$ with $w_0=t_1$, $w_i=t_2$ at $i=1,4,14,16$, and $w_i=t_3$ elsewhere. Let $p=t_1t_2^4t_3^{16}$. Every starting point sees the same product once per circuit. For $p\ne1$,
$$
 \boxed{\mathcal G=(I-A)^{-1}=\frac{\sum_{m=0}^{20}A^m}{1-p}},
 \quad \mathcal G_{ij}=\frac{\prod_{k=0}^{m-1}w_{j+k}}{1-p},
 \quad m=(i-j)\bmod21.
$$
The empty product is one. Multiplication by $I-A$ telescopes, proving the identity without any convergence assumption. The repeated-loop series requires $|p|<1$. At $p=1$ the inverse is singular, including the unit-gain sign-only case.

### Which measurement gives 17/13?

All 21 diagonal entries equal $1/(1-p)$. Negating $t_2$ leaves $p$ unchanged. Off-diagonal paths crossing an odd number of middle stations reverse sign. The ordinary trace stays $21/(1-p)$.

Let $D_j$ project onto the three grades and use the monograph's depth weights $Y_s=D_1+sD_2+D_3$. Then
$$
 \operatorname{tr}(Y_s\mathcal G)=\frac{17+4s}{1-p},\qquad
 \boxed{\frac{\operatorname{tr}(Y_0\mathcal G)}
 {\operatorname{tr}(Y_{-1}\mathcal G)}=\frac{17}{13}}.
$$
The same ratio holds for $\mathcal G-I$ when $p\ne0,1$. The weights enter through the measurement. The parity sign of $t_2$ by itself yields no such ratio. If the two propagators differ the ratio acquires $(1-p_{-1})/(1-p_0)$. Proof 35's transparent reference uses finite-pass slopes. Its unit return makes an unregularized resolvent singular.

### Direct comparison with the reflected bonds

For each actual contrast operator $T$, compute the same weighted ratio with $\mathcal G=(I-CTY_s)^{-1}$, holding that kernel fixed in numerator and denominator. The table uses exact rational inversions, rounded for display.

| Kernel | $s=+1$ | $s=-1$ |
|:--|--:|--:|
| Last digit | 1.30827525 | 1.28628101 |
| Tensor product | 1.30602233 | 1.30090901 |
| Grade-diagonal model, away from poles | 1.30769231 | 1.30769231 |

Consequently the reflected geometry alone has yet to supply the Chapter 6 stiffness rule.


# 4. The solar shell as an interface

[Theorem 9(a–d)](../../proofs/sst-mountain-scale/) uses a continuous potential and an **outside-minus-inside conormal jump**. Its uniform swept shell has constant interior potential for constant response. For that source the anomalous $Q_2$ vanishes. To test a nonuniform perturbation, specify its jump independently.

Take the Galactic axis along $z$, $R=r_J$, $A=\mu\operatorname{diag}(1,1,\eta)$, $\mu=3/5$, $\eta=7/5$. Assume the same constant response on each side, regularity at the centre and decay at infinity. For a signed jump $j(n)$ in acceleration units solve
$$
 \nabla\cdot(A\nabla\phi)=0\quad(r\ne R),\qquad
 [\phi]=0,\qquad[n\cdot A\nabla\phi]=j(n).
$$
The unique solution follows from the constant-tensor fundamental solution and continuity of the single-layer potential,
$$
 \phi(x)=-\frac{R^2}{4\pi\sqrt{\det A}}\int_{S^2}
 \frac{j(n)\,d\Omega}{\sqrt{(x-Rn)^TA^{-1}(x-Rn)}}.
$$
This solves the full interface problem. For the interior Hessian put $B=A^{-1}$ and $q=n^TBn$. Differentiation gives
$$
 H_{ij}(0)=-\frac{1}{4\pi R\sqrt{\det A}}\int j(n)
 \left[\frac{3(Bn)_i(Bn)_j}{q^{5/2}}-\frac{B_{ij}}{q^{3/2}}\right]d\Omega.
$$
The axisymmetric traceless coefficient is $Q_2=H_{zz}-(H_{xx}+H_{yy})/2$. A separate isotropic trace can remain because $A:H=0$ is the equation here. A non-axisymmetric tide can have additional components.

### Which fourth harmonic?

Only the azimuthal average enters this projection. Write it as $j_4 P_4(t)$ for a pure degree-four source, $t=n_z$. If the model instead specifies the normalized cubic harmonic $j(n)=j_* f(n)$ in port coordinates, with
$$
 f(n)=\tfrac52\left(\sum n_i^4-\tfrac35\right),
$$
then $j_4=j_* f(e)$, where $e$ is the Galactic direction in that frame. This follows by averaging a degree-four harmonic around the axis and evaluating at its pole. Thus $f([100])=1$, $f([111]/\sqrt3)=-2/3$. The projection changes sign with orientation. A quadrature residual tabulated against host direction alone does not specify a spatial jump on the shell.


# 5. Exact fourth-to-second degree transfer

Set $b=1/\eta=5/7$, $k=1-b$, $D=1-kt^2$. The preceding Hessian yields
$$
 Q_2=\mathcal K\frac{j_4}{R},\qquad
 \mathcal K=-\frac{1}{\mu\sqrt\eta}\int_0^1
 P_4(t)\frac{kD+3[b^2t^2-(1-t^2)/2]}{D^{5/2}}\,dt.
$$
At $\eta=1$ orthogonality makes this vanish. At the solar ratio, substitute $\sqrt{k}t=\sin\theta$. The moments reduce to integrals of $\cos^{2j-4}\theta$ for $j=0,1,2,3$. The result is
$$
 \boxed{\mathcal K=\frac{1349375}{768}
 -\frac{504475\sqrt{10}}{512}\arctan\!\sqrt{\frac25}
 =-0.134249522556877\ldots}
$$
Independent numerical quadrature agrees within $10^{-48}$. The coefficient is dimensionless. No factor involving Saturn's radius multiplies this quadratic tide.

**Conditional solar illustration.** Assign the earlier maximum residual as a positive fourth-degree jump, $j_4=(6.7\times10^{-14})(4.3\times10^{-9})=2.881\times10^{-22}\ \mathrm{m\,s^{-2}}$. With $R=1.44$ pc this gives $Q_2=-8.70\times10^{-40}\ \mathrm{s^{-2}}$. The magnitude is about $3.91\times10^{12}$ times smaller than the paper's quoted $3.4\times10^{-27}\ \mathrm{s^{-2}}$ upper one-standard-deviation edge. This is a scale comparison using the cited paper, without an independent ephemeris analysis. The jump amplitude, its sign and the mapping from port sampling to a physical shell remain inputs.

### Why an interior-only solution differs

Let $z$ and $h$ now denote axial distance divided by $R$ and squared cylindrical radius divided by $R^2$. Use dimensionless polynomials
$$
 f_2=z^2-\eta h/2,\qquad f_4=z^4-3\eta hz^2+3\eta^2 h^2/8.
$$
Both satisfy the anisotropic equation. Matching the sphere at $h=1-z^2$ gives the following exact alternatives.

* For $n\cdot A\nabla\phi=j_4P_4$ on the **inside**, $\phi/(Rj_4)=25f_2/287+125f_4/492$ up to a constant. Then $Q_2=(85/287)j_4/R$.
* For boundary potential $V_4P_4$, $\phi/V_4=(12+300f_2+875f_4)/1187$. Then $Q_2=(1020/1187)V_4/R^2$.

These different coefficients show why specifying the interface matters. For Theorem 9's shell the jump formulation in section 4 applies.
