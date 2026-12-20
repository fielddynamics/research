# Which hexagonal port does the interface select?

**The symmetric interface does not select a unique directed port or the signed cycle $13\to17\to21\to13$.** A face exchange maps the step-one field to the negative of the step-two field. Any fixed instrument insensitive to exchange and overall sign must give the same reading at these two steps. The conclusion holds for every initial triple of lateral values.

The [balanced measurement criterion](../v4/wiring/) does identify station 7 as a candidate reference on each face. With A encountered first, B last and the detector on the last face, that gives edge 0. Even then a separate physical condition must distinguish the two ends of that edge. The results below separate selection before inspecting the desired readings from fitting a detector that could reproduce them.

[Geometry and six-sector integration](hex-boundary/) · [All six readings, bond rates, Floquet polynomials and dual filter](verification.md) · [Selection checks](selection.py) · [Exact output](selection.txt)

[Directional power and 30 tests](flux/) · [Can the power ratio determine acceleration?](flux/acceleration.md)

[Khronon kinetic weights](carrier/kinetic.md) · [Continuous electromagnetic layers and the six-site cycle](carrier/layer.md) · [Verification and monograph status](carrier/)

[Vacancy state counting](vacancy/) · [Stationary and closed alternatives](vacancy/alternatives.md) · [AQUAL energy and angular frame](vacancy/aqual.md)

## 1. Boundary and symmetry

Use the two concentric, coplanar, half-turned congruent triangular faces of the [original proposal](../). The shared hexagon has area $2/3$ of a face. In three dimensions, literal face contact of two regular tetrahedra of circumradius $\rho$ requires centre spacing $2\rho/3$ along their common face normal and the assumed relative twist. A projected aperture requires its own propagation model. In cube coordinates with tetrahedral vertices at alternating $(\pm1,\pm1,\pm1)$, the recentered face along a body diagonal has vertices given by permutations of $(-4/3,2/3,2/3)$. Intersecting with its negative gives the six permutations of $(2/3,0,-2/3)$.

Write the ordered vertices as $(pq,rq,rp,qp,qr,pr)$. The $6\times3$ incidence matrices $A,B$ pick the first and second labels respectively. The initial signal is a difference of face traces, $y_0=Dx$ with $D=A-B$ and $x=(p,q,r)^T$. For unitary pair reflections preserving each pair mean and reversing its difference, define

$$
S_A=AA^T-I,\quad S_B=BB^T-I,\quad U=S_BS_A,\quad y_n=U^ny_0.
$$

With $R$ the forward cyclic shift by one vertex, face exchange is $J=R^3$. The rotations form $C_3\times C_2$ with generators $R^2,J$. The ordered encounter $U$ instead obeys $U^3=I$, $JUJ=U^{-1}$. It rotates the alternating triples in opposite senses. These are reflections chosen from a lossless boundary model. The area geometry by itself does not prescribe their dynamics.

Each simultaneous permutation of $p,q,r$ preserves the two incidence pairings. Before adding a mark, the three edges on each face are equivalent. Even the torsion input $(0,1,1)$ admits exchange of $q,r$. Selecting the reference by the largest incident signal cannot distinguish these two. Moreover $(I+R^2+R^4)D=0$. Every linear scalar pickup invariant under $R^2$ annihilates these fields at every step, since $U$ commutes with $R^2$. A measurement of summed power can still be nonzero.

## 2. A test that does not assume a local analyzer

Because $JD=-D$,

$$
\boxed{y_2=U^{-1}Dx=JUJDx=-Jy_1.}
$$

Consequently $f(y_2)=f(y_1)$ whenever $f(-z)=f(z)$ and $f(Jz)=f(z)$ and both readings exist. This covers normalized intensities whose numerator and denominator respect face exchange, including detectors with a fixed spatial weighting replicated on the opposite face. In particular any fixed common amplitude even under exchange and difference amplitude odd under exchange yield equal squared readings at steps one and two. A detector that remains dark on both steps does not give a numerical cycle.

For the entire boundary the natural parity readout is $17+4y^TJy/(y^Ty)$. It gives $13,19,19,13$ for every nonconstant triple. A separate natural measurement is to recover the best constant displacement on each pair. The equal-weight least-squares estimates are $c_A=A^Ty/2$ and $c_B=B^Ty/2$, since $A^TA=B^TB=2I$. Put $h=(3I-\mathbf1\mathbf1^T)x/2$. Multiplying the incidence matrices gives

| Step | $c_A$ | $c_B$ | $17+8c_A^Tc_B/(\|c_A\|^2+\|c_B\|^2)$ |
|---:|---|---|---:|
| 0 | $h$ | $-h$ | 13 |
| 1 | $-h$ | 0 | 17 |
| 2 | 0 | $h$ | 17 |
| 3 | $h$ | $-h$ | 13 |

The table holds also for a single matched coordinate with $h_i\ne0$. The torsion seed gives $h=(-1,1/2,1/2)^T$. The apparent change between steps one and two is which face has the signal. Neither has an in-phase return on both leads. These are two distinct candidate measurements. Neither is a measured constitutive law.

## 3. How far the independent station data select the reference

The unique $C^7$ orbit meeting each grade once is $(0,7,14)$, identified here with $(p,q,r)$. This identification of the triple with physical lateral ports is an assumption. Extracting these coordinates by $P$ gives the bond and stiffness compressions

$$
m=PMP^T=\operatorname{diag}(45,11,11)/81,\qquad
k=PKP^T=\operatorname{diag}(0,0,2)/3.
$$

A difference row $l$ already has $l\mathbf1=0$. Require that it reject the same offset after the indicated operation, $lm\mathbf1=0$ or $lk\mathbf1=0$. These two tests give distinct vertex sets before using the torsion seed.

| Operation | Difference up to sign | Vertices |
|---|---|---|
| Tensor amplitude | $r-q$ | 1, 4 |
| Junction stiffness | $p-q$ | 0, 3 |

An adjacent edge containing both types must be $k=0$ on B or $k=3$ on A, where edge $k$ means $(k+1,k)$ modulo six. Thus the common label is $q$, station 7. The rule uses a proposed rejection of uniform offsets, not an experimentally derived boundary condition. The stiffness force is zero along the second difference. The earlier [wiring analysis](../v4/wiring/) shows why a force-only probe cannot supply it.

If the instrument is on the last encountered face, A then B gives 0, and B then A gives 3. Either face can be last. Interchanging them reverses the dynamics. A directed source or an independently specified receiver would fix that choice.

## 4. Inverse test of every lossless local polarization

This section uses the requested sequence as a test. It cannot establish that nature selects the detector. Let $v_n$ be the two adjacent samples at step $n$. A fixed complex unitary matrix maps them to common and difference amplitudes $(a_n,b_n)$. Measure

$$
17+4\frac{|a_n|^2-|b_n|^2}{|a_n|^2+|b_n|^2}.
$$

On the incident difference space $(I+U+U^2)D=0$, so $v_1=-v_0-v_2$. Endpoints 13 and 21 require nonzero inputs $v_0,v_2$ mapping to the two opposite coordinate axes. They must be orthogonal. Then 17 at the intervening step requires equal norms. Conversely, if the two columns of $V=[v_0\ v_2]$ satisfy $V^\dagger V=\lambda I$ with $\lambda>0$, the normalized adjoint of $[v_2\ v_0]$ implements that measurement. Independent output phases are undetermined. An overall scalar attenuation does not affect the test.

| Reflection order | Edges satisfying the Gram test on $(0,1,1)$ | Intersection with balanced edges |
|---|---|---|
| A then B | 0, 4 | 0 |
| B then A | 1, 3 | 3 |

The two possible directed choices are related by face exchange. This is a classification of compatible detectors. It does not supply a mechanism for them.

## 5. What a polarization measurement must resolve

On edge 0 with A first, the three real inputs are $(0,-1),(-1,1),(1,0)$. For a lossless analyzer the real part of its signed measurement matrix on real inputs is

$$
G=\begin{pmatrix}c&d\\d&-c\end{pmatrix},\qquad c^2+d^2\le1.
$$

Indeed the full Hermitian matrix is a unitary conjugate of $\operatorname{diag}(1,-1)$, with the missing imaginary component accounting for the inequality. The three normalized biases are $(-c,-d,c)$. Thus the instrument produces $17-4c,17-4d,17+4c$.

* **Two physical chamber inputs.** Converting to common and difference amplitudes with the ordinary Hadamard gives $G=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$, so the readings are $17,13,17$.
* **Two inputs already representing the parity amplitudes.** The desired order requires $c=1,d=0$. This gives full sensitivity to which endpoint carries the signal. A swap of those endpoints reverses the sign of this observable. The local symmetric pair reflection alone preserves the sum and reverses the difference. It does not identify the endpoints as the two parity axes.

The mean of 17 for this seed survives every analyzer with $d=0$. The mean alone cannot identify $c$ or the endpoint orientation.

**A test independent of the cycle.** On the proposed edge drive one endpoint, then the other, then both equally in phase. With unit-normalized inputs the signed biases are $c,-c,d$ in the order $(1,0),(0,1),(1,1)/\sqrt2$. The directed interpretation predicts $+1,-1,0$ and the ordinary chamber interpretation predicts $0,0,+1$. Check the same drives on the opposite edge with source and receiver reversed. A controlled quadrature input tests any imaginary cross term. If the electronics or boundary loading changes relative gains, first measure the two-channel power Gram matrix. The lossless classification assumes it is proportional to the identity.

## Reproduce

Use Python 3.10 or newer with SymPy and assertions enabled. From this folder run

```sh
python selection.py > selection.txt
python hex-boundary/verify.py > hex-boundary/results.txt
python verify_hex_and_v4.py > results.txt
```

The first script imports [the repository model](../v4/model.py). The second independently integrates the sectors. The third is standalone and also writes [both exact polynomials](polynomials.txt). [Recorded boundary output](hex-boundary/results.txt) · [Combined verification output](results.txt).
