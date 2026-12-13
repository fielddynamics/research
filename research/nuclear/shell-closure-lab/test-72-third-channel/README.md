# Test 72 · A third probe and a missing triangle

[Plan](TASK.md) · [Ten Python tests](test_sweeps.py) · [200 readouts](responses.csv)

## Finding

The [Test 48](../test-48-mode-routing/) grade filters generate a genuine third probe direction. All sixteen carbon loads excite only **one independent combination** of the three. Moreover, the 120-degree plane of the three nonzero parent labels is exactly in the kernel of the rotation average. The [Test 71](../test-71-common-response/) construction requires access to information upstream of that average.

## Where the triangle lives

Let $o_0,o_1,o_2,o_3$ be the four completed 16-cell parents of [Test 45](../test-45-hexagram-return/). They are orthogonal, each of squared norm 16. Write $m=(o_1+o_2+o_3)/3$ and $v_i=o_i-m$ for $i=1,2,3$. Then

$$
v_i^T v_j=16(\delta_{ij}-1/3),\qquad
\cos\angle(v_i,v_j)=-1/2\quad (i\ne j).
$$

The fixed $o_0$ is perpendicular to the resulting plane. In the three nonconstant columns of the four-point Hadamard matrix, the original four rows describe a regular tetrahedron with cosine $-1/3$. Centering only the three side rows removes their axial component and gives the same 120-degree geometry. Once a fixed label has been distinguished, this centering is canonical. It does not specify a coupling strength or the scale assigned to each input.

The trigram rotation $R$ cycles $1\to3\to2\to1$. Its average $T=(I+R+R^2)/3$ sends all three nonzero parents to $m$. Consequently $T v_i=K v_i=0$ for the storage projector $K$. This holds for these parent differences. An arbitrary linear map may still send the surviving components into a plane, but it cannot reconstruct the discarded label differences. Permuting the three radix-four sweep factors is another operation. They commute, so all six orders give the identical Walsh matrix.

## Closing the probes under the existing operations

Start from the two orthogonal mixed probes with projector $M$. Repeatedly append their images under each operator and take a basis of the column span until the dimension stops growing. This produces the smallest invariant probe space. Its orthogonal projector measures all components accessible in that space at once. It is an upper bound for a passive readout confined to the space and is not a particular time sequence.

| Probe space | Dimension | Carbon rank | Peak raw keV | Peak stored keV |
|---|---:|---:|---:|---:|
| Original | 2 | 1 | 12.0923 | 12.0923 |
| Three prefix grades | 3 | 1 | 24.1847 | 12.0923 |
| Three partial Walsh transforms | 5 | 1 | 18.1385 | 12.0923 |
| Both families | 6 | 1 | 24.1847 | 12.0923 |
| Entire invariant, exchange-odd sector | 7 | 1 | 24.1847 | 12.0923 |

Every family has ten silent carbon placements, six responsive placements and four silent completed controls, for raw and stored preparations. The keV values use the [Test 49](../test-49-reset-symmetry/) calibration and fixed denominators. They are conditional contributions. The CSV uses omitted index 4 for a completed parent.

**Proof of the rank obstruction.** Write $Z$ for the 64 by 16 raw inventory matrix, $J$ for trigram exchange and $B=T(I-J)/2$. The two probes lie in $B$. Every grade and every partial Walsh transform commutes with $R$ and $J$. The verifier checks the full Gram identity

$$
Z^TBZ=2Z^TMZ,\qquad \operatorname{rank}(BZ)=1 .
$$

Thus even arbitrary linear combinations and products of the two operator families cannot give independent responses outside that line on these inputs. The new grade direction is the partner projector $V=(D_3-D_2)(2MD_2M)(D_3-D_2)$. It satisfies $MV=KV=0$ and $Z^TVZ=Z^TMZ$. The raw signal doubles in squared norm if the partner is measured too. Storage eliminates it entirely. This is why three independent probe vectors do not imply three independent inventory signals.

## Keeping the original probes and adding one free row

The four raw loads omitting quartet zero, one per parent, have Gram matrix $12I_4$ and all give zero under $M$. Their denominators sum to $112/5$. A single additional row of norm at most one can supply total squared response at most 12 on these four loads. The smallest normalized response is therefore at most $15/28$, equivalent to 60.893535 keV. Precomposing that row with a contraction cannot increase the bound.

The earlier feasibility proof allowed all three rows to change. Appending a row to the original pair cannot attain the comparison simultaneously. The next study determines how much freedom survives each stage.

Run **python -B test-72-third-channel/test_sweeps.py** from the lab root with SymPy.
