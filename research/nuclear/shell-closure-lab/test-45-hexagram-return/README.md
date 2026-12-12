# Test 45 · Which hexagram modes return after three projections?

**Completed · Exact rational matrix calculation**

[Task](TASK.md) · [Verifier](verify_return.py) · [Ranks](registers.json) · [Quartet Gram matrices](subspaces.csv)

## Hypothesis and method

Does having 64 cells force the power fraction $1/64$ for a closed quartet pattern? Start with the [hexagram addresses](https://github.com/fielddynamics/research/blob/main/research/exploratory/i-ching/tetb-coordinates/README.md), [common mode](https://github.com/fielddynamics/research/blob/main/research/exploratory/i-ching/COMMON_MODE_AND_SHARED_ZONE_PROOF.md) and [Walsh rotation](https://github.com/fielddynamics/research/blob/main/research/exploratory/i-ching/SHARED_ZONE_WALSH_ROTATION.md). The calculation uses the binary encoding and introduces no energy scale.

Write each hexagram as two three-bit strings $(a,b)$, lower then upper, with the bottom line of each most significant. Pair corresponding bits into base-four digits $2a_i+b_i$. The first digit specifies a 16-cell parent. The first two specify a four-cell group. Define permutation matrices by their action on the basis, with mod-two dot products in the transform.

$$R(a,b)=(b,a\oplus b),\qquad J(a,b)=(b,a),\qquad
 W_{(a,b),(c,d)}=(-1)^{a\cdot d+b\cdot c}/8.$$

Let $T=(I+R+R^2)/3$. The 63 nonzero addresses occur in 21 triples, giving rank 22 including the fixed zero address. The diagonal projector $Q$ keeps 40 addresses where at least one of $a,b,a\oplus b$ equals 0 or 7. The extended projector $P=Q+(I-Q)(I+J)/2$ also retains exchange-even components elsewhere. Remove the common line with $F=ff^\top/30$ where $f(a,b)=[a=0]+[b=0]+[a=b]$. This is a particular invariant vector, distinct from the uniform vector.

## Observations and proof

For $L=Q,P$ compute the following operators.

$$K=LT-F,\quad M=\tfrac43(K-KWKWK),\quad C=(2K-I)(2WKW-I).$$

The [verifier](verify_return.py) multiplies the explicit rational 64 by 64 matrices, checks $K^2=K=K^\top$, $M^2=M=M^\top$, $KM=M$, $C^\top C=C^3=I$, and verifies the following identity entry by entry with $K_1=CKC^\top$ and $K_2=C^\top KC$.

$$U=K K_1 K_2 K=(K-M)-\tfrac18 M,\qquad U^\top U=(K-M)+\tfrac1{64}M.$$

| Register | Contrast rank $K$ | Unchanged | Mixed $M$ | Mixed even / odd under $J$ |
|---|---:|---:|---:|---:|
| Q | 13 | 7 | 6 | 4 / 2 |
| P | 17 | 15 | 2 | 0 / 2 |

Three unprojected turns give the identity. With projections, only the mixing subspace acquires amplitude $-1/8$. For a signal $s$ with $Ks\ne0$, put $w=\|Ms\|^2/\|Ks\|^2$. The mixing subspace returns $w/64$ of the initial contrast power. The **total** return is $1-63w/64$. The power removed by projection is $63w/64$. Whether a physical system dissipates anything requires a dynamical law.

## How a quartet can excite these modes

For parent $i$, column $j$ of $B_i$ is the indicator of the four addresses $ij*$. Define $D_i=B_i^\top K B_i$ and $N_i=B_i^\top M B_i$. With complex quartet amplitudes $z$ the weight is $z^\dagger N_i z/(z^\dagger D_i z)$. The maximum follows from the largest generalized eigenvalue on the range of $D_i$, since $\ker D_i\subseteq\ker N_i$. The verifier restricts to an exact basis of that range.

| Register | Parent | All four equal | Maximum, unrestricted amplitudes |
|---|---|---:|---:|
| Q | 0 | 5/13 | $8/15+\sqrt{31}/30$ |
| Q | 1, 2, 3 | 5/21 | 1 |
| P | 0 | 0 | 0 |
| P | 1, 2, 3 | 0 | 1 |

**Selection rule for P.** At parent 0 the entire quartet subspace misses the mixed modes. For any nonzero $i$, let $j,k$ be the two remaining nonzero digits. Direct multiplication gives $N_i=(e_j-e_k)(e_j-e_k)^\top/3$. Consequently

$$\|M B_i z\|^2=|z_j-z_k|^2/3.$$

The signal measures a difference between two quartet amplitudes. Equal amplitudes cancel. For $i=1$ the choice $(0,0,1,-1)$ gives $w=1$ because $(D_i-N_i)(e_j-e_k)=0$. This demonstrates why the pure mode exists even though four identical groups do not excite it. Exchange-even symmetry after the threefold average also explains the zero for a filled parent in P.

## Summary and reproduction

Closure alone supplies neither the required signal nor a conversion of projected power into MeV. The exact result applies to these two projectors and this address assignment. [Test 46](../test-46-quartet-modes/) constrains the loads using the carbon and oxygen inventories. Run **python test-45-hexagram-return/verify_return.py** from the lab root with SymPy. The expected mixing ranks are 6 and 2.
