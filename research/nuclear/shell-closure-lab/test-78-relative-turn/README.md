# Test 78 · A relative turn from two Walsh sign tables

[Plan](TASK.md) · [Ten exact checks](test_relative.py) · [All 64 addresses](permutation.csv)

## Hypothesis

Can the [Test 65 tables](../test-65-walsh-keys/chords.csv) turn the joint sine and cosine coordinates of [Test 77](../test-77-joint-read/) while leaving the other four coordinates alone? A common turn cannot do this because the common rotation has already been averaged out.

## Construction and proof

A word is $x=(p,q,r)$ with each digit a pair of bits. Define $[p,q]=p_1q_0+p_0q_1$ modulo two and extend the pairing by addition over digits. Write $W_{xy}=(-1)^{[x,y]}/8$ and let $\rho$ fix zero and cycle $1\to3\to2\to1$. Use the following sign vectors and twisted swaps.

$$
d_k(x)=(-1)^{[p,\rho^k q]+[r\ne0]},\qquad
B_k(p,q,r)=(\rho^k q,\rho^{-k}p,r).
$$

The exponent uses an indicator for the last digit. In order $k=0,1,2$ the codes are 001100000, 001010000, 001110000. Write $D_k$ for the diagonal matrix of $d_k$. We use column permutations acting on address vectors.

1. Summing the Walsh kernel over $p$ forces $q$ to one value. The remaining two-digit sum gives $4(-1)^{[p',\rho^k q']}$ at output digits $p',q'$. The last digit contributes $-2(-1)^{[r'\ne0]}$. Thus $Wd_k=-d_k$.
2. Polarizing the exponent gives $d_k(x)d_k(y)d_k(x+y)=(-1)^{[B_k x,y]}$ with bitwise addition. The middle product $WD_kW$ has entries $-d_k(x+y)/8$. Multiplying by the outer signs therefore gives $F_k=D_kWD_kWD_k=-B_kW$.
3. Each $B_k$ preserves the pairing, so commutes with $W$. As $W^2=I$, the forward turn uses exactly two distinct sign tables.

$$
S=F_1 F_0=B_1 B_0,\qquad S(p,q,r)=(\rho p,\rho^{-1}q,r).
$$

The third sign table independently constructs the reverse $F_2 F_0=S^T$. Direct integer multiplication checks all matrix entries. We obtain $S^3=I$ with four fixed addresses. The common turn $R$ commutes with $S$, while trigram exchange $J$ satisfies $JSJ=S^{-1}$. A choice of forward direction breaks exchange symmetry.

## Observations and interpretation

Let $T=(I+R+R^2)/3$ and let $E_2$ average the last digit. On the six-dimensional image of $E_2T$, $S$ fixes $1,a,b,ab$ with $a=4[p=0]-1$, $b=4[q=0]-1$. For nonzero $p,q$ use $c=3[p=q]-1$ and $z=[q=\rho p]-[q=\rho^{-1}p]$. Set both to zero if either digit is zero. In the orthonormal basis $U=(c/\sqrt{72},z/\sqrt{24})$,

$$
SU=U\frac12\begin{pmatrix}-1&-\sqrt3\\\sqrt3&-1\end{pmatrix},
\qquad E_2T\left(I-\frac{I+S+S^T}{3}\right)=UU^T.
$$

This proves a discrete 120° rotation on the only two coordinates removed by averaging the relative turn. Turning the second digit alone acts identically on this subspace, so these observations cannot identify a unique microscopic operation. The sign tables establish availability in the algebra. A physical mechanism selecting them and a time scale remain open.
