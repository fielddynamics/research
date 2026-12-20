# Five signed contrasts in the projective plane

The centered Chapter 5 indicator generates a basis of the 21 Chapter 6 contrasts under either Singer switch. In fact, every two-plus, three-minus signing of a cyclic $(21,5,1)$ difference set has this property. The proof below separates this statement from the question of which tensor modes the indicator excites.

See [the address dictionary](../02-addresses.md), [the joint decomposition](../03-receivers.md) and [the two switches and resolvent](../04-closure.md).

Run both scripts with Python 3 and SymPy in this directory.

```sh
python torsion_line.py
python all_lines.py
```

[Reference output](results.txt) includes the signed correlations and polynomial coefficients. [Enumeration results](classification.txt) give the additional determinant class.

| Switch | Signed Gram matrix | Response with independent gains |
|---|---|---|
| Chapter order | [Gram L](Gram-L.csv) | [Response L](response-L.txt) |
| Alternative order | [Gram H](Gram-H.csv) | [Response H](response-H.txt) |

The two Gram CSVs use zero-based row and column order. The response text files give the common denominator, the exact signed numerator for independent grade amplitudes and its equal-gain specialization, followed by all 21 component numerators. The inner product uses unit station vectors. Divide the projected response by five for a unit input and unit readout along the same direction.

## The core and five pieces

A frequency point $p$ determines a plane $\Pi_p$ of 16 addresses satisfying $p^Tx=0$ over $\mathbb F_4$. The five points of a projective line come from a two-dimensional frequency subspace. Its annihilator is a one-dimensional address subspace of size four. Any two distinct points span the frequency subspace, so every pair of planes intersects in exactly this core. Counting gives $4+5(16-4)=64$.

For the Chapter 6 numbering the indicator satisfies

$$
8m=3\mathbf1+h_7+h_{14}-h_9-h_{15}-h_{18}.
$$

Its mean is $3/8$. With signed weights $s_p$ on a projective line, consider $m=(c+\sum s_ph_p)/8$, $h_p=4[ p^Tx=0]-1$. For a mixed signing the two values away from the core differ by one. Hence binarity requires $c-\sum s_p=4$. If $r$ points carry plus signs, the core value becomes $(1+2r-5)/2=r-2$. Only $r=2,3$ work. The two-plus choice has $c=3$ and picks out two disjoint pieces of size $16-4=12$. Reversing all signs and setting $c=5$ gives its complement. For the chapter line the core is $(a,a,a)$ and the positive planes are $a=c$ and $a=b$ in address coordinates. This identifies a mask, without assigning a torsion field.

## Two orders of the same line

Start at $(1,0,0)$ with $\omega^2=1+\omega$. Use either the chapter shift $L(a,b,c)=(\omega c,a+c,b+c)$ or $H(a,b,c)=(c+\omega a,a+c+\omega b,b+\omega c)$. Preserve signs on projective points under reindexing. The two orders give different permutations of the points. In each ordering let $C$ move forward one place and $B=[v,Cv,\ldots,C^{20}v]$.

| Shift | Plus | Minus | Determinant of Gram matrix |
|---|---|---|---|
| L | 7,14 | 9,15,18 | $2^{38}$ |
| H | 15,18 | 3,5,19 | $2^{22}43^2$ |

The unsigned incidence matrix has Gram matrix $4I+\mathbf1\mathbf1^T$. The signed Gram matrix is circulant with $r_0=5$ and $r_k=\pm1$ for each other lag. Its invertibility is checked separately. In the chapter order, the 21 rotated masks therefore span the 21-dimensional contrast space after centering. This says nothing about recovering 24 independent component values.

## Why every such signing generates a basis

**Theorem.** Let $D$ be a cyclic $(21,5,1)$ difference set. Put two $+1$ and three $-1$ entries on its five positions, with zeros elsewhere. The translates of the resulting vector form a basis over the reals. Reversing every sign gives the same conclusion.

**Proof.** Put $f(X)=\sum_{j\in D}s_jX^j$. The basis matrix is $f(C)$ since its first column is $f(C)e_0$. Its determinant is the product of $f$ evaluated at all 21st roots of unity. It suffices to exclude zeros of orders $1,3,7,21$.

1. At one, $f(1)=-1$. A zero of prime order $p=3$ or $7$ would require divisibility by the monic integer polynomial $1+X+\cdots+X^{p-1}$. Evaluating at one would force $p$ to divide $-1$.
2. Write a primitive 21st root as $uv$ with $u$ of order three and $v$ of order seven. Group the sum by residue modulo seven,
   
   $$
   f(uv)=\sum_{r=0}^6 a_r v^r,\qquad a_r=\sum_{j\equiv r\ (7)}s_j u^j.
   $$
   
   Over $\mathbb Q(u)$ the degree of $v$ is $\varphi(21)/\varphi(3)=6$, because $u,v$ together generate the 21st cyclotomic field. Thus the only relation of degree at most six is a multiple of $1+X+\cdots+X^6$. Vanishing would require seven equal coefficients.
3. Exactly one unordered pair of support positions coincides modulo seven. Its two ordered differences are 7 and 14, each used once. The other three positions occupy singleton residue classes. Hence some coefficients vanish and three are nonzero single terms. They cannot all agree.

This proves invertibility. In particular, if $C$ acts by shifting the unit contrast basis, then

$$
\operatorname{span}\{C^k(m-\tfrac38\mathbf1):0\le k<21\}=V_{21}.
$$

**Exhaustive check.** The script fixes one support point at zero, tests every choice of four others for unique differences and removes translations. There are two representatives, $(0,1,4,14,16)$ and $(0,1,6,8,18)$. For each, the ten sign assignments give the following combined counts. Translation multiplies the basis by a power of an even 21-cycle, so it preserves the determinant. No support has a nontrivial period, since two distinct translates meet in only one position.

| Basis determinant | Cases up to translation | Including translations |
|---:|---:|---:|
| $-524288$ | 2 | 42 |
| $-260096$ | 12 | 252 |
| $-88064$ | 6 | 126 |

These 420 cases count signed vectors in fixed cyclic coordinates. They do not count distinct physical interfaces or inequivalent projective geometries.

## Fano incidence and tensor projections

The binary subplane meets the chapter line at $101,110,011$ (stations 7, 14 and 15). Of the 21 lines, seven are secants with three binary points and fourteen are tangents with one. Indeed, a line equation restricted to binary triples gives one or two independent binary constraints by separating the coefficients of $1$ and $\omega$. The nonzero solution count is three or one. Rank one means its normal is proportional to a binary triple, giving seven choices.

The all-bright projector in fixed central-zero coordinates is $E^{\otimes3}$ with $E=\mathbf1\mathbf1^T/4+dd^T/12$, $d=(3,-1,-1,-1)$. For each fixed nonempty set of nonzero frequency coordinates the all-bright vector is the normalized sum over all projective classes with that support. There are $3^{k-1}$ such classes for support size $k$. Each binary point of the secant has squared projection $1/3$. The other two points share the same three-coordinate support, so their equal negative coefficients add coherently. The bright squared norm is $3/3+4/9=13/9$. The two- and three-circulating sectors contribute $8/3$ and $8/9$ respectively.

If both subdivisions use centre $a$, put $y=b+a,z=c+a$. In those coordinates $8m-3=d(y)+d(z)-d(y)d(z)$, which is entirely bright for an interface centred at zero in those relative coordinates. This changes the physical alignment of the bond with the mask if only one of them is transformed. A common change of basis on both preserves overlaps.

## Response

For $A=CJ$ and $J$ diagonal with gains chosen by last nonzero frequency coordinate, put $p=t_1t_2^4t_3^{16}$. The response is $\sum_{k=0}^{20}A^kv/(1-p)$ for $p\ne1$. At equal gains the numerator of the projected response is $5+\sum_{k=1}^{20}r_kt^k$. Its value at one is one, so the resolvent retains a pole. For all cyclic shifts, $\sum_k r_k=(\sum_j v_j)^2=1$.
