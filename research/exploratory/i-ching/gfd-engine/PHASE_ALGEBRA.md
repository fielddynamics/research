# Which line phases open the scalar?

**Six binary phase patterns open the scalar at second order. They are exactly the six Yang Hui words on the TIME face.** A different operation, applying phases only to the channel digit, first opens it at tenth order and requires four distinct phases. Both calculations use the original 24 signed addresses in B with power six.

## The six-line sign test

Use the [TetB convention](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/exploratory/i-ching/field-closure/05-closure/cube/README.md) with lower trigram then upper trigram, bottom first. Each address $i$ is three paired digits $(c,u,k)$ with missing digit $f=c\oplus u\oplus k$. The [Yang Hui pattern](LINE_GATE.md) has $\chi(i)$ equal to the sign of $(c,u,k,f)$ or zero for repetitions.

Select six-bit mask $m$. Multiply each input by the sign of the parity of its selected lines,

$$z_m(i)=\tfrac12\chi(i)(-1)^{m\cdot i}.$$

This preserves the 24 occupied addresses. Flipping lines by XOR instead changes their addresses, as in [Study 13](LINE_GATE.md). For this test a mask's paired digits $(a,b,d)$ specify which binary characters act on $c,u,k$. Write $W_{a,c}=(-1)^{a\cdot c}$ for the two-bit Walsh matrix. Summing the 24 permutations gives

$$
2\sum_i z_m(i)=\det W_{[a,b,d,0],:}=16\chi(m)\, [a\oplus b\oplus d=0].
$$

The unrestricted matrix has determinant 16. The four rows must be distinct. The six surviving masks are 29, 30, 43, 46, 51 and 53, precisely the words 123, 132, 213, 231, 312 and 321. Each has multinomial multiplicity 105 and missing digit 0. The use of ordinary binary dot products fixes this sign convention.

For the isolated cell the scalar origin and its first derivative start at zero. On the signed support each B tile couples to the scalar through two steps with $(H^2)_{128,i}=2$ in local B indexing. Equivalently the exact matrix check below gives $(H^2z_m)_{128}=16\chi(m)$ on the six masks. The local contact force initially multiplies the occupied tiles by a common factor, and cannot reach the origin in two derivatives. Thus for those masks

$$o_m(t)=-8\chi(m)t^2+O(t^3).$$

For the other 58 masks a face permutation negates the entire launch while leaving the scalar fixed. If $a\oplus b\oplus d$ is nonzero, translate all four labels by a digit pairing to one with this sum. Such a translation is even and flips the Walsh factor. Otherwise the repeated-row cases use only zero and at most one nontrivial character. Swapping two labels on which that character agrees preserves the Walsh factor and reverses the alternating sign. By equivariance and uniqueness the scalar then stays zero for all regular times, including with the contact term. The check in **phase_algebra.py** tests all 64 launches in the actual isolated engine at both $g=0$ and $g=1$.

## A single determinant in address and physical space

If phase control uses only lines 1 and 4, it varies only $c$. The [energy-register theorem](ENERGY_REGISTER.md) gives the isolated scalar's tenth-order term in terms of

$$
D=\det[a_j^{y_l}],\qquad a_j=e^{i\theta_j},\quad y=(-2,0,1,2).
$$

Take $T$ with rows $S_j$ the tetrahedral corners, $q=-T^T\theta/4$, and $\bar\theta$ the mean angle. Then $TT^T=4I-J$ and $\sum_l y_l=1$ imply

$$D=e^{i\bar\theta}\det[\exp(-i(S_j\cdot q)y_l)].$$

The second determinant is precisely the Fourier polynomial of the [24-site scalar orbit](RANGE.md), with unit amplitude at the representative site. This is a change of variables. An arbitrary phase assignment is not a wave vector selected by the dynamics.

## Exact maximum for channel phases

Factoring the determinant gives $|D|=|\sum_j a_j|\prod_{j<l}|a_j-a_l|$. Thus repeated phases or four equally spaced phases give zero. In particular no choice of four fourth roots of unity in this **channel-only** family can activate the scalar.

A maximum exists by compactness and is positive. Rotate so that $r=\sum_j a_j>0$. The monic polynomial of the phases is $F(z)=z^4-rz^3+e z^2-r p z+p$ with $p=\prod_j a_j$. At a positive maximum all roots are distinct. Differentiating $\log|D|$ in each angle gives $\sum_{l\ne j}\cot((\theta_j-\theta_l)/2)=2\sin\theta_j/r$. Using $F''(a_j)/F'(a_j)=2\sum_{l\ne j}(a_j-a_l)^{-1}$ and comparing the two highest coefficients yields the polynomial identity

$$rz^2F''+(z^2-3rz-1)F'=(4z+r)F.$$

The remaining coefficients give $e=2r^2-2$, $5e=3(p+1)$ and $e=pe$. The possibilities for $(p,e,r^2)$ are $(1,6/5,8/5)$ and $(-1,0,1)$. Their squared magnitudes $r^2|\operatorname{disc} F|$ are respectively $442368/3125$ and $108$. The larger is attained by

$$
\theta=(\alpha,-\alpha,\beta,-\beta),\qquad
\cos\alpha,\cos\beta=\frac{\sqrt{2/5}\pm\sqrt{6/5}}{2}.
$$

This maximizer is unique up to permutation and a common phase. The maximum $|D|$ is $384\sqrt{15}/125$. At $g=1$ the leading scalar magnitude coefficient is $\sqrt{15}/5625$. Reorder the phases to $(\alpha,-\beta,\beta,-\alpha)$ and subtract $\alpha$ from each. Independent rotations of lines 1 and 4 by $x=\beta-\alpha$ and $y=-\beta-\alpha$ then produce exactly $(0,y,x,x+y)$. The optimum concerns the leading coefficient, with no claim of maximum finite-time response or spontaneous phase selection.

Run **OPENBLAS_NUM_THREADS=1 python -B phase_algebra.py** for the symbolic discriminants, Fourier checks and binary tests.
