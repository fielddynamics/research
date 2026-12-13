# Test 77 · What separate digit totals miss

[Plan](TASK.md) · [Ten tests](test_joint.py) · [Power ledger](joint.csv) · [Run all 30 checks](../run_interference_30.py)

## Findings

No passive linear read confined to separate parent and quartet totals can reach the inherited carbon comparison simultaneously across all sixteen placements. The best possible weakest response is **102.616883 keV** versus 112.829570 keV. This bound allows arbitrary output dimension. The existing storage rule already contains information beyond those totals. Its six independent responses on these inventories split into three from separate totals and three from joint patterns.

The comparison is a retrospective diagnostic using the [Test 49](../test-49-reset-symmetry/) conversion. It is not an absolute binding prediction. The placements are alternative encodings of one carbon inventory.

## 1. A ceiling for all separate linear reads

Use the [Test 45](../test-45-hexagram-return/) six-bit register, with three base-four digits $p,q,r$. Let $E_p,E_q$ be the two averaging projectors keeping a single digit, $E_0$ the common mean and $E_{pq}$ the average keeping both digits. The parent and quartet totals determine exactly the component

$$
A=E_p+E_q-E_0,\qquad L=E_{pq}-A .
$$

These orthogonal projectors have ranks 7 and 9. In the lab notation $E_p=E_1$, $E_{pq}=E_2$. A load $y=y_{pj}$ fills 12 unit cells in parent $p$, omitting the quartet with second digit $j$. Its squared parent, quartet and common powers are 9, 3 and $9/4$. Thus

$$
\|Ay\|^2=39/4,\qquad \|Ly\|^2=9/4,\qquad \|y\|^2=12.
$$

A linear map $C$ that only sees the marginals satisfies $C=CA$. If $C$ is jointly passive, $\|Cy\|^2\le\|Ay\|^2$. This also holds for complex outputs and cycle-averaged squared norms by taking the output space to be the space of square-integrable signals with normalized time measure. It requires a common linear map and passivity of the total measurement. It does not cover nonlinear processing, unaccounted power or a time evolution that reads the original joint record before computing the totals.

The largest denominator $d_{pj}=\|Ky_{pj}\|^2$ is $54/5$ at $(0,0)$. The largest possible minimum normalized power is $(39/4)/(54/5)=65/72$. The read $C=A$ attains this ceiling. Even the strongest such read falls short on that placement. Therefore a globally adjustable phase within a passive marginal read cannot solve the common-response task.

**Capacity control.** Append to $A$ the orthogonal projection onto the single vector $Ly_{00}$. The resulting rank-eight projection raises the minimum ratio to $10/9$. The test chooses that direction to rescue the limiting placement. It establishes sufficient available power to exceed the threshold, without showing a match across all placements. Completed parents have $Lo_p=0$.

## 2. The six coordinates of the joint record

Use the threefold average $T$ of the trigram rotation. On the subspace constant inside each quartet, an orthogonal basis of the invariant part is given by the following six functions.

| Source | Functions |
|---|---|
| Separate totals | $1$, $a=4[p=0]-1$, $b=4[q=0]-1$ |
| Joint structure | $ab$, $c$, $z$ |

The last two vanish when either digit is zero. Otherwise $c=3[p=q]-1$ and $z$ is zero on equal digits, $+1$ on $(1,3),(3,2),(2,1)$ and $-1$ in reverse. With the three nonzero labels placed at angles $0,2\pi/3,4\pi/3$ in that order, $c=2\cos(\phi_q-\phi_p)$ and $z=(2/\sqrt3)\sin(\phi_q-\phi_p)$. The phases here label orientations, with no dynamical frequency assumed.

The squared norms of the six columns are $(64,192,192,576,72,24)$. Test 05 checks their projector equals $TE_{pq}$ exactly. Only $z$ changes sign on trigram exchange. Applying $K$ preserves the two three-dimensional ranks and total rank six. The images of the two parts are generally no longer orthogonal.

## 3. An exact identity for the measured powers

Let $f$ be the original common-line vector from Test 45, with squared norm 30. The verifier multiplies all 64-by-64 matrices exactly. For **any** signal $x$ constant within each quartet it finds

$$
\|Kx\|^2=\|Tx\|^2-\frac{|f^T x|^2}{30}-\frac{|z^T x|^2}{48},
\qquad
\|Mx\|^2=\frac{|z^T x|^2}{48}.
$$

Here $M$ is the rank-two mixed probe projector. Storage is $K=PT-ff^T/30$, where $P$ keeps all shared-zone addresses and the exchange-even part elsewhere. The discarded exchange-odd power on the invariant quartet space is exactly the last term. The mixed probe measures that same amount of power on these inputs. Equality of squared norms does not imply equality of the corresponding vectors.

For nonzero parent and omission labels, the rotation power is always 4. The tested values are

| Labels | Common-line loss | Orientation loss | Stored power |
|---|---:|---:|---:|
| Equal | 2/15 | 0 | 58/15 |
| Different | 8/15 | 1/3 | 47/15 |

Consequently the equal-minus-different gap is

$$
\boxed{\frac{11}{15}=\frac25+\frac13}.
$$

Also $2\langle KAx,KLx\rangle=-(f^T Ax)(f^T Lx)/15$ for real quartet signals. This cross term comes from removing the common line. It is distinct from the time-dependent interference in [Test 75](../test-75-cycle-coherence/). The table records both decompositions of the same stored power.

## Scope and reproduction

This explains an ordering **inside the normalization already used by the model**. These fractions are dimensionless. They do not constitute a new derivation of the oxygen discrepancy. A subsequent test would need an independent physical mechanism coupling to the joint coordinates and an independent energy scale.

Run **python -B test-77-joint-read/test_joint.py** from the lab root. The CSV uses omission 4 for the completed controls.
