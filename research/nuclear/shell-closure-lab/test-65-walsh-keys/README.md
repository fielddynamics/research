# Test 65 · A 64-key Walsh operator and the shared zone

[Task](TASK.md) · [Exact verifier](verify_keys.py) · [Census](counts.json) · [All 280 chords](chords.csv) · [Address conventions](../test-45-hexagram-return/)

## Question and finding

Can the six binary lines supply 64 independent signed controls? Yes, provided each control is a gain applied to a Walsh component. Three additional requirements isolate four masks up to global sign. **The product of the four masks gives the shared-zone reflection used in Test 45.** The requirements are explicit choices. The product identity was found after the census. No masses enter this calculation.

## Three different quantities

Use the lab pairing $[x,k]=a\cdot d+b\cdot c$ mod 2 for $x=(a,b), k=(c,d)$, with three bits per trigram. Set $H_{kx}=(-1)^{[x,k]}$ and $W=H/8$. The orthogonality sum gives $H^2=64I$ and $W^2=I$.

1. A read $f$ is a list of 64 address amplitudes. Every such list has a unique multilinear expansion $f(x)=\sum_k\widehat f_k(-1)^{[x,k]}$ with $\widehat f=Hf/64$. The characters are products of six sign variables. For a sign input, each coefficient lies on the 65-point grid $-1,-31/32,\ldots,1$ and $\sum_k\widehat f_k^2=1$. The samples also obey $\sum_k\widehat f_k\widehat f_{k\oplus t}=[t=0]$ by transforming $f^2=1$. The 64 outputs cannot be dialed independently. The norm-preserving read $Wf$ has a different scale and can reach 8 on these inputs.
2. A gain list $g$ acts by $U_g=W\operatorname{diag}(g)W$. It has 64 independent real controls. A sign chord has $2^{64}=18\,446\,744\,073\,709\,551\,616$ possibilities because conjugation is one-to-one. The two choices are phase preservation and phase reversal. The on/off alphabet $0,1$ gives the same count of projections. Continuous gains from $-1$ to $1$ give infinitely many contractions. Sign chords are orthogonal involutions and $U_gU_h=U_{gh}$. Globally opposite chords have identical intensity observations.
3. The impulse response is $U_g e_0=Hg/64=\widehat g$. Every other column is an XOR translation of this one. Equal power everywhere means $|\widehat g_x|=1/8$ for each address. Such sign tables are called **bent Boolean functions** in sign notation. A single impulse then sends $1/64$ of its power to each output. A general multi-address input can interfere.

## Which matrices are polynomials?

Let $X_i$ flip bit $i$. These six commuting involutions generate the 64 translations $X^t$. Precisely the matrices commuting with every translation can be written as

$$
U_g=\sum_{t\in\mathbb F_2^6}\widehat g_t X^t .
$$

Indeed translation symmetry makes each matrix entry a function of the XOR of its row and column. The 64 kernel values determine the matrix. The array of $64^2$ entries of **any** matrix is a polynomial function on twelve sign variables if both the row and column are inputs. For an operator polynomial, include diagonal modulations $Z^v e_x=(-1)^{[x,v]}e_x$. The $4096$ matrices $X^tZ^v$ form a basis. Different shifts have disjoint diagonals and equal shifts give orthogonal Walsh rows under the Frobenius inner product. Thus every real matrix has this two-family expansion. In contrast $p(W)=aI+bW$ since $W^2=I$. One fixed Walsh matrix alone cannot generate arbitrary matrices.

## Method and observations

Use the rotation $R(a,b)=(b,a\oplus b)$ and exchange $J(a,b)=(b,a)$ from Test 45. Because $W$ commutes with both, commuting sign operators are exactly the corresponding invariant masks.

| Requirement | Free binary controls or remaining count |
|---|---:|
| Unrestricted signs | 64 controls |
| Invariant under $R$ | 22 controls, one constant-frequency gain plus 21 triples |
| Invariant under $R,J$ | 15 controls, one singleton, seven triples and seven sixes |
| $R$ and flat impulse power | 280 masks with $g(0)=+1$ |
| $R,J$ and flat impulse power | 28 masks with $g(0)=+1$ |
| $R$ and $Wg=-g$ | 10 masks with $g(0)=+1$ |
| $R,J$ and $Wg=-g$ | **4 masks with $g(0)=+1$** |

Fix $g(0)=+1$ throughout the census. Flatness forces $\sum g=\pm8$. The sum is 1 modulo 3, hence it is $-8$. This excludes $Wg=+g$ and requires twelve negative triples among the 21. The verifier starts with all $2^{21}$ choices, keeps the $\binom{21}{12}=293930$ that meet this sum, and checks every orbit output using integers.

### Independent polynomial reconstruction

Write $g=(-1)^q$ using arithmetic mod 2. Define

$$
D_i=a_i+b_i+a_ib_i,\quad
S_{ij}=a_ib_j+a_jb_i,\quad
T_{ij}=a_i a_j+b_i b_j+a_i b_j.
$$

All nine functions are invariant under $R$. The CSV code gives their coefficients in order $D_1,D_2,D_3,S_{12},T_{12},S_{13},T_{13},S_{23},T_{23}$. The verifier independently generates 512 distinct polynomials. It checks that the 280 with nondegenerate polar form give exactly the same set as the exhaustive search. To see why the polar test works, the autocorrelation at shift $t$ is $(-1)^{q(t)}$ times the sum of a linear character from $q(x+t)+q(x)+q(t)$. It vanishes precisely when that character is nonconstant. Vanishing at all nonzero shifts is equivalent to flat Walsh power by Fourier inversion. This classification is for this six-bit rotation. It does not classify general Boolean functions.

## The four-mask identity

The four surviving exponents are particularly simple,

$$
q_0=D_1+D_2+D_3,\quad q_1=D_1+S_{23},\quad
q_2=D_2+S_{13},\quad q_3=D_3+S_{12}.
$$

The first mask is the tensor product of three copies of $(+,-,-,-)$. Each of the others retains one digit and couples the remaining two. Their product cancels all three single-digit terms, giving the sign

$$
g_*=\prod_{i=0}^3g_i=(-1)^{S_{12}+S_{13}+S_{23}}.
$$

The exponent is an alternating bilinear form with radical $\{000,111\}$. On the two-dimensional quotient it is zero exactly when the two cosets are dependent. Over $\mathbb F_2$ that means $a$, $b$ or $a\oplus b$ is 000 or 111. This is exactly the old address test for $Q$. There are $6\cdot4=24$ excluded addresses. Hence, with the fixed sign convention,

$$
\operatorname{diag}(g_*)=2Q-I,\qquad
\prod_{i=0}^3 U_{g_i}=W(2Q-I)W.
$$

The shared zone is the positive part of the **sign mask**. Its orthogonal projection is $(I+\operatorname{diag}(g_*))/2$. A negative sign preserves power and does not delete an address.

### Return on the two mixed modes

Keep the extended contrast $K$ and mixed projector $M$ of [Test 45](../test-45-hexagram-return/). On the rotation-invariant exchange-odd space of [Test 49](../test-49-reset-symmetry/), $K=Q$ because the common line is even and $P=Q$ on odd vectors. This space contains the range of $M$ and is preserved by $W$. Using $KWKWK=K-3M/4$ and $KM=M$ yields

$$
L=KW(2Q-I)W,\quad LM=-M/2,\quad L^3 M=-M/8,\quad (L^3 M)^T L^3 M=M/64 .
$$

The verifier checks all matrix entries exactly. The projection after **each** composite operation is essential. Without it the four-mask operator preserves all power. The impulse split and the three-pass mixed return are distinct statements.

## Summary and reproduction

The extra symmetries lead from 64 controls to four particular masks, then to the earlier shared-zone rule. They do not supply a nuclear energy scale or a dynamical reason to choose the four. Run **python -B test-65-walsh-keys/verify_keys.py** from the lab root with NumPy and SymPy. The next experiment tests a single diagonal operation against the existing carbon budget.
