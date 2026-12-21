# Where the 24 differences sit in the 21 contrasts

**Gravity Field Dynamics · Volume I · Mathematical note for Chapters 5 and 6**

The 24 difference addresses in Chapter 5 occupy one line in the Singer indexing of Chapter 6 in a precise sense. Their indicator, after subtracting its mean, has exactly five nonzero contrast coefficients. The line follows from the chapter conventions alone. The bond calculation in the next section introduces a physical modelling choice.

## 1. A five-term formula for all 64 addresses

Write an address as $x=(a,b,c)$ over $\mathbb F_4$, using $0,1,2,3$ for $0,1,\omega,\omega^2$, with $\omega^2=\omega+1$. The central choice on face $a$ is the digit $a$ at either subdivision. The difference indicator $m$ equals one if exactly one of $b,c$ equals $a$. Each face has $2\times3=6$ such addresses.

Use Proof 35, Lemmas 1 and 2. Starting at $v_0=(1,0,0)$, iterate
$$
v_{i+1}=L v_i,\qquad L(r,s,t)=(\omega t,r+t,s+t).
$$
The unnormalised contrast is $h_i(x)=4[ v_i^Tx=0 ]-1$, with brackets denoting an indicator. This is the sum of the three nonconstant additive characters of the field evaluated at $v_i^Tx$. The unit vector is $u_i=h_i/(8\sqrt3)$.

**Proposition.** With the zero-based station numbers used in Chapter 6,
$$
\boxed{8m=3\mathbf1+h_7+h_{14}-h_9-h_{15}-h_{18}.}
$$

**Proof.** Put $p=[a=c]$ and $q=[a=b]$. Direct iteration yields $h_7=4p-1$ and $h_{14}=4q-1$. Substitution into $m=p+q-2pq$ gives $8m=3+h_7+h_{14}-h_7h_{14}$. In the character product each term has frequency $r(1,0,1)+s(1,1,0)$ with $r,s$ nonzero. Grouping by the three values of $r/s$ gives the three projective classes at $9,15,18$, each with coefficient one. This proves the formula.

The five stations form $D+14$ modulo 21 for $D=\{0,1,4,14,16\}$. They are precisely the classes whose three frequency coordinates sum to zero. The mean is $3/8=24/64$. Orthogonality makes this five-term support unique in the stated basis.

**What is identified?** The formula marks where differences may be written. It contains no torsion values, directed-edge signs or law for a falling body. In particular, an arbitrary assignment of 24 values does not have this five-term support.


# 2. A complete operator for the proposed bond rule

The PDF specifies a single planar overlap. Assume the entries act on amplitudes with the ordinary sum inner product. At every fixed prefix $ab$, apply the same matrix to the last digit, placing $c=a$ last and the three other digits first. No transfer between prefixes is included. With $R_a$ the permutation to this order, the 64-dimensional operator is
$$
 P=\bigoplus_{a,b}R_a^T W R_a,\qquad
 W=\frac19\begin{pmatrix}0&2&2&1\\2&0&2&1\\2&2&0&1\\1&1&1&6\end{pmatrix}.
$$
Lateral order is immaterial. Simultaneous multiplication of all digits by $\omega$ commutes with $P$. Its invariant subspace consists of the mean and 21 contrasts.

## Why station 7 exchanges amplitude with the mean

Put $z=c+a$. The local constant and $d=4[z=0]-1$ transform as
$$
 W\mathbf1=\tfrac23\mathbf1+\tfrac19d,\qquad
 Wd=\tfrac13\mathbf1+\tfrac49d.
$$
Globally $d=h_7$. In the orthonormal pair $(\mathbf1/8,u_7)$ the matrix is
$\frac19\left(\begin{smallmatrix}6&\sqrt3\\\sqrt3&4\end{smallmatrix}\right)$.
All other contrasts are orthogonal to this invariant pair. Starting in $u_7$, two transmissions give amplitude $19/81$ back in $u_7$ if the mean persists, or $16/81$ if removed after each step. This test uses no routing switch.

## Five identical blocks on the other twenty contrasts

In coordinates $(a,b,z)$ a frequency $(r,s,t)$ becomes $(r+t,s,t)$. The first two entries stay fixed because the bond acts on $z$ alone. For each nonzero projective prefix, fix its scale. The four possible last frequencies give one coarse pattern and three fine ones. The local four-point Walsh transform replaces the constant by its normalized column and splits $d$ equally across the other three. The lateral zero-sum subspace has eigenvalue $-2/9$. These facts give the following complete blocks, with the coarse station first.

$$
 K=\frac19\begin{pmatrix}6&1&1&1\\1&0&2&2\\1&2&0&2\\1&2&2&0\end{pmatrix}
 \qquad
 \begin{array}{c|ccc}
 0&2&8&11\\1&6&10&20\\4&3&17&19\\14&9&15&18\\16&5&12&13
 \end{array}
$$

Including station 7 as the fifth member of each quartet gives the five Singer lines through station 7. The difference indicator occupies the fourth quartet and station 7, plus the mean. The six independent fine-to-coarse transfers found earlier are one per quartet plus the transfer to the mean.


# 3. Does the bond produce a serial return?

**No under this extension.** Remove the global mean after each transmission. In the block order above the resulting contrast operator is
$$
 T=[4/9]\oplus K^{\oplus5},\qquad
 \mathrm{spec}(T)=\{(4/9)^1,(7/9)^5,(1/3)^5,(-2/9)^{10}\},
$$
where superscripts in the spectrum denote multiplicity. Each block stays separate. Without mean removal the first scalar becomes the two-dimensional block in section 2. Neither operator visits all 21 stations in succession.

## Even an added Singer switch leaves mixing

Let $Cu_i=u_{i+1\bmod21}$. Proof 35, Theorem 1 assumes transmission diagonal in the station basis. Here $Tu_0=2u_0/3+(u_2+u_8+u_{11})/9$. One input reaches four outputs before the switch.

**Stronger obstruction.** Every entry of $T$ is nonnegative and $T$ is invertible. For any permutation switch $S$, a column of $ST$ has multiple positive entries. Its support cannot shrink on further steps. Indeed, any $k$ columns of an invertible matrix occupy at least $k$ rows, and nonnegative amplitudes cannot cancel. Thus no positive power of $ST$ is a scalar identity. This argument concerns the stated station basis and permutations without phases.

The exact calculation for $C$ starts with one unit at station 0. After 21 steps, the amplitude at station 1 is $1.68187\times10^{-5}$ with the mean removed, or $2.70521\times10^{-5}$ with it retained and the switch fixing the mean. A serial return would give zero there. With removal, the total output intensity is $3.53107\times10^{-9}$.

## Consequences for gravitational coupling

The determinant gives $|\det T|^2=2.33737\times10^{-20}$. Its 21st root is $0.11619234$. This number measures the geometric mean of squared singular values. It differs from $\alpha\simeq0.00729735$ and the determinant squared differs from the returned intensity. The bond therefore supplies no derivation of the proposed $G$. The $17/13$ slope rule and coupling to matter remain separate assumptions.

One could route the orthogonal eigenmodes to recover a serial product, but that changes which patterns the switch visits. A physical proposal would have to explain that routing and rederive the response weights. A direct test in the original basis is to excite station 0 and measure stations 2, 8 and 11 before switching. This model predicts amplitude $1/9$ at each.

**Sources.** Chapter 5 dictionary, [Proof 35 at the reviewed revision](https://github.com/fielddynamics/research/blob/38152b2225cb14138971237a96acc20c3f2b0544/proofs/hadamard-gravity/proof.tex), and the supplied *Four-Port Field Closure* summary, pp. 8–9.

## 4. A reflected example on the same five stations

Keep the face-relative order of Section 2, but reflect each uncovered tip into its own tile. Call this last-digit operation $B$. The constant survives and the mean no longer exchanges amplitude with station 7. There is still mixing within a quartet.

Set $u=a+b$, $v=a+c$. At fixed $a,b$, the three fine patterns $h_9,h_{15},h_{18}$ are $d(u+\lambda v)$ as $\lambda$ runs through the nonzero field elements, with $d(t)=4[t=0]-1$. Each has zero mean over $v$. Its value at $v=0$ is $d(u)$, so its projection onto the central contrast $d(v)$ is $d(u)d(v)/3$. By the five-mark identity this is $(h_9+h_{15}+h_{18})/3$. The [reflected eigenvalues](04-closure.md) are $5/9$ on that direction and $2/9$ on its lateral complement. Hence
$$
 B h_9=\frac29 h_9+\frac19(h_9+h_{15}+h_{18}).
$$
By contrast $B h_{14}=h_{14}$ and $B h_7=5h_7/9$. The [direct calculation](verify_reflected_station.py) constructs the stations independently and compares all 64 entries. This example assumes one reflected bond per prefix, with no switch or mixing between prefixes. It does not address every possible three-level interface.
