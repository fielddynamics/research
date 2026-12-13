# Test 73 · How many outputs survive each stage?

[Plan](TASK.md) · [Ten tests](test_rank.py) · [Rank thresholds](thresholds.csv) · [Completed-parent constraints](controls.csv) · [Native probes](../test-72-third-channel/)

## Question and answer

How many real output coordinates must a single passive linear map have to attain the same carbon comparison at all 16 placements? We allow all rows to change, with no requirement of silence on completed parents. The minimum is **3 on raw addresses, 4 after rotation averaging and 6 after storage**. This count concerns a specified linear representation. It is not a count of physical ports.

The inputs are the [Test 71](../test-71-common-response/) carbon vectors $y_{pj}$. Each is a full parent minus quartet $j$. Let $Z$ collect them as columns and let $d_{pj}=\|Ky_{pj}\|^2$ be the fixed denominator. Take $L=I,T,K$ respectively. For each stage seek one contraction $A$ on the stage output with

$$
\|ALy_{pj}\|^2/d_{pj}=t,\qquad
t=722109248/727474761\simeq0.99262447.
$$

The [Test 49](../test-49-reset-symmetry/) energy scale is $Q_3/64=113.66793140625$ keV. Each lower bound holds even if all responses merely have to reach or exceed $t$. Each upper construction gives ratio **one**, using the denominator convention but no oxygen residual. Multiplying its amplitudes by $\sqrt t$ fits the comparison exactly. That last step uses oxygen as an input. The unscaled witnesses all miss by the same 838.36 eV discussed in [Test 44](../test-44-oxygen-screening/).

| Input | Inventory rank | Outputs required | Upper bound on worst placement with one fewer output |
|---|---:|---:|---:|
| Raw $Z$ | 16 | 3 | 107.789920 keV |
| Rotation mean $TZ$ | 6 | 4 | 109.679583 keV |
| Stored $KZ$ | 6 | 6 | 110.456973 keV |

The first upper bound is sharp. The other two suffice to prove the output counts. Averaging can increase the required output count because the denominators stay fixed while the signal available for redistribution shrinks.

## 1. Raw

The two-channel bound follows from the inverse Gram argument of Test 71. Retake the construction there with output lengths $\sqrt{d_{pj}}$ in place of $\sqrt{td_{pj}}$. Its three squared singular values are $c_0,3c_1/2,3c_1/2$, all below one. This gives a contraction at unit ratio without completing its rows or fitting the target.

## 2. Rotation mean

There are six different averaged inputs, with multiplicities $1,3,3,3,3,3$. In the order $00,01,10,11,12,13$ their Gram matrix splits into two orthogonal blocks,

$$
G_0=\begin{pmatrix}12&8\\8&28/3\end{pmatrix},
\qquad G_1=\tfrac43 I_4+\tfrac83\mathbf1\mathbf1^T .
$$

The subscript here groups the fixed parent and the other three. Let $a,b$ be the sums of squared singular values of the restrictions of $A$ to these two subspaces. For three outputs $a+b\le3$. If every ratio is at least $\rho$, the first input gives $(54/5)\rho\le12a$. The last four denominators sum to 14. Their input covariance has eigenvalues $12,4/3,4/3,4/3$. Hence $14\rho\le32/3+4b/3$, since the operator can put at most unit gain on the top direction. Together these imply $\rho\le55/57<t$.

**Four-output witness.** Prescribe an output Gram matrix $B$ in these same blocks. The first is $B_0=ss^T$ for $s=(\sqrt{54/5},\sqrt6)^T$. The second is

$$
B_1=G_1-\tfrac23 ee^T-rr^T,\quad
e=(0,0,1,-1)^T,\qquad
r=(\sqrt{2/15},\sqrt{2/15},\sqrt{1/5},\sqrt{1/5})^T.
$$

The verifier proves $0\le B_i\le G_i$ in the positive semidefinite ordering. The ranks are 1 and 3. The diagonal of the lifted Gram matrix equals all sixteen denominators. If $U$ is the matrix of the six independent inputs and $C^TC=B$, then $A=C(U^TU)^{-1}U^T$ is a contraction giving those outputs. This is an existence construction, with no assertion of uniqueness.

## 3. Stored

The positive eigenvalues of $Z^TKZ$ are

$$
36,\quad(62+2\sqrt{601})/5,\quad4,\quad4,\quad(62-2\sqrt{601})/5,\quad2.
$$

Their sum is $354/5$. Five passive real outputs lose at least the smallest eigenvalue by the variational principle, so $\rho\le1-2/(354/5)=172/177<t$. Six suffice by isometric coordinates on the range of $KZ$. This identity read returns the entire denominator by definition. Its six independent directions comprise five exchange-even and one exchange-odd combination.

## A separate prediction for the completed controls

Suppose every stored carbon ratio reaches at least $t$. For the loss operator $D=(I-A^TA)^{1/2}$ we have $\|DKy_{pj}\|\le\sqrt{(1-t)d_{pj}}$. Within parent $p$ the four carbon vectors sum to three copies of the complete vector $o_p$. Taking norms gives

$$
\frac{\|AKo_p\|^2}{\|Ko_p\|^2}\ge
1-\frac{(1-t)(\sum_j\sqrt{d_{pj}})^2}{9\|Ko_p\|^2}.
$$

The resulting lower bounds are **99.17245%** for parent zero and **99.04654%** for each other parent. They apply only if the same passive response is used on the stored inputs, including the controls. They are constraints on the proposed readout, not observed nuclear energy fractions.

Run **python -B test-73-stored-rank/test_rank.py** from the lab root.
