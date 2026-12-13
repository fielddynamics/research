# Test 71 · Can the same response cover every placement?

[Plan](TASK.md) · [Ten Python tests](test_common.py) · [Bounds](limits.csv) · [Calibration](../test-49-reset-symmetry/)

## Result

With one fixed real linear contraction and two measured channels, at least one of the sixteen raw carbon placements has a response of at most **107.789920 keV**. That upper bound is attained simultaneously at every placement. The target of 112.829570 keV lies **5.039650 keV** above it. Three measured real channels suffice to construct a simultaneous fit if completed parents can respond. If the corresponding completed parent must be silent, even an unlimited number of passive channels cannot attain the target.

These are conditional statements about this inventory model and the old carbon energy conversion. The 16 placements are possible encodings of the same inventory, not 16 independent mass measurements. Requiring the same target at all placements tests insensitivity to these labels. A physical assignment that selects a specific placement is a different hypothesis.

## Setup

Write $o_p$ for the completed 16-address parent and $b_{pj}$ for its four disjoint quartet indicators. A raw carbon load is $y_{pj}=o_p-b_{pj}$. Use $d_{pj}=\|Ky_{pj}\|^2$ as in the previous studies. Normalize the mixed probes to orthonormal rows and absorb everything upstream into a single two-row matrix $A$ with operator norm at most one. This includes arbitrary passive linear mixing, all sign words at any depth and the stored preparation by including $K$. The question is to maximize the smallest value of

$$
r_{pj}=\|Ay_{pj}\|^2/d_{pj}.
$$

The target ratio is $t=722109248/727474761$. The reporting scale is $7274.74761/64$ keV. The optimization uses the denominators, not the target.

## 1. A sharp two-channel bound without a completed-parent constraint

Within each parent the four carbon vectors have Gram matrix $4I+8\mathbf1\mathbf1^T$, whose inverse is $G=I/4-\mathbf1\mathbf1^T/18$. Different parents are orthogonal. Let $Z_p$ be the four rows of output vectors for parent $p$. Least-norm interpolation gives

$$
2\ge\|A\|_F^2\ge\sum_p\operatorname{tr}(Z_p^T G Z_p)
\ge\sum_p l_p^T G l_p,
$$

where $l_p$ collects the four output lengths. The first step uses two singular values bounded by one. For the last step, all off-diagonal entries of $G$ are negative so aligning the four outputs minimizes the required cost at fixed lengths.

Write $s_p=(\sqrt{d_{pj}})_j$. If the smallest ratio is $r$, all lengths satisfy $l_p\ge\sqrt r\,s_p$ componentwise. For the four actual denominator vectors $Gs_p$ is strictly positive, verified symbolically. Expanding around $\sqrt r\,s_p$ leaves a nonnegative linear term and a positive semidefinite quadratic term. Thus with $c_p=s_p^T Gs_p$,

$$
r\le r_*=\frac{2}{\sum_p c_p}=0.948287865997\ldots .
$$

**Attainment.** There are two costs, $c_0\simeq0.91671843$ and $c_1=c_2=c_3\simeq0.39744859$. For each parent choose all outputs parallel with lengths $\sqrt{r_*}s_p$. Choose the four directions as

$$
(1,0),\quad(0,1),\quad(\sqrt h,\sqrt{1-h}),\quad(-\sqrt h,\sqrt{1-h}),
\qquad h=\frac{\sum_p c_p/2-c_0}{2c_1}.
$$

Here $0<h<1$. The two cross terms cancel and the minimum-norm lift has $AA^T=I_2$. Test 07 extends the rows to an orthogonal operation on the original 64 addresses and verifies the effective projector. This establishes sharpness over unrestricted passive real transformations.

**Three channels.** Give parent zero a direction along the first coordinate and give the other three equal-cost parents directions spaced by 120 degrees in the remaining plane. Set the output lengths to $\sqrt t\,s_p$. The squared singular values of the minimum-norm lift are $t c_0,3t c_1/2,3t c_1/2$, all below one. Three orthogonal within-quartet differences permit completion to orthonormal rows without changing any carbon or completed-parent output. Test 05 verifies the full construction. This witness uses the target explicitly and selects new readout directions. Its purpose is to establish the minimum output dimension, not to derive a third physical channel or predict a mass. The result is for real amplitudes. A complex output can contain two real quadratures.

## 2. Silence of the completed parent

Suppose $A o_p=0$. Then $A y_{pj}=A(y_{pj}-3o_p/4)$. The vector in parentheses has squared norm 3. Since the smallest denominator is $47/15$,

$$
r_{pj}\le 3/d_{pj}\le45/47<t .
$$

**This single-placement obstruction is independent of the number of measured channels.** More generally a response reaching $t$ requires $\|Ao_p\|\ge (4/3)(\sqrt{td_{pj}}-\sqrt3)$ by the triangle inequality. The controls are a model condition and are not direct experimental observations of chamber silence.

A stronger simultaneous bound follows by summing the outer products of all carbon loads. For the orthogonal projector $E$ onto the span of the 16 individual quartets,

$$
\sum_{p,j}y_{pj}y_{pj}^T=4E+2\sum_p o_p o_p^T.
$$

For two passive channels and all four controls silent, total output power is at most 8. Since $\sum d_{pj}=354/5$, the minimum ratio is at most $20/177$, or **12.843834 keV**. Test 06 attains this by constructing four sets of output vectors with zero sum within each parent, at the prescribed lengths. Within parent zero the two largest unmatched lengths are balanced by two symmetric vectors. In the other parents two opposite pairs suffice. Mirroring the last two parents cancels off-diagonal entries. The code gives the directions and checks $AA^T=I_2$.

## 3. Stored inputs

For input $Ky$ use the covariance of the stored carbon vectors. Test 08 checks the nonzero eigenvalues exactly. The two largest are $36$ and $(62+2\sqrt{601})/5$. Their sum bounds the total response of any two-row contraction by the variational principle. Dividing by $354/5$ gives an upper bound of **93.448719 keV** on the smallest response. The dark bound from section 2 still applies. Sharpness for the stored case is open.

## 4. What unlimited sign sequences add

Individual address sign flips and individual Walsh sign flips are reflections with normals $e_i$ and $We_j$. Their inner product is $\pm1/8$. Each product rotates its two-plane through an angle with $2\cos\theta=-31/16$. A rational multiple of $\pi$ would make this rational quantity an algebraic integer, hence an integer. Therefore powers are dense in the circle of that plane. Test 10 checks the trace and basis identities.

The Lie algebra of the closed group consequently contains every skew generator $e_i\wedge We_j$. Since the Walsh columns span the whole space, these span all skew matrices. The closure contains the connected rotation group and one reflection, hence the full orthogonal group. The raw two-channel maximum is therefore a supremum for unrestricted sign words. Exact finite equality does not follow from density. The two-channel upper bound cannot be evaded by running more steps.

## Reproduction and next question

Run **python -B test-71-common-response/test_common.py** from the lab root. The next physical input needed is an independent rule determining whether a placement is selected, how many real response components exist, and whether a completed parent must have zero mixed response. Changing a phase schedule alone cannot resolve the simultaneous two-channel obstruction.
