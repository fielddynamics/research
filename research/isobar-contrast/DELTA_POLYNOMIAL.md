# A polynomial for the changes in the recursive network

[Python verifier](verify_delta_polynomial.py) · [All 63 steps](delta-polynomial.csv) · [Results](delta-polynomial.json) · [Figure PDF](delta-polynomial.pdf) · [Underlying network](RECURSIVE_QUARTETS.md)

The [isotope benchmark](../nuclear/shell-closure-lab/test-01-independent-pairs/) tests a proposed conversion of the dimensionless weights to binding energies.

After the first cell, the 64-address walk has 63 additions. Exactly **21 add no independent loop, 21 add one, and 21 add two**. Weighting the middle grade by $s$ gives

$$\boxed{\mathcal D(s,z)=(17+4s)(1+z+z^2)}.$$

The coefficient of $z^j$ counts steps that add $j$ independent cycles. The same coupling polynomial appears in each coefficient. A second calculation below derives the weight of the filtered resonance from the actual links. It reproduces the 61 archived spectra's leading weights from 4 through 64 cells within $3.0\times10^{-15}$ in this run.

![Changes in resonance weight for the two interfaces](delta-polynomial.png)

## 1. Why the coefficients agree

Use the sequential base-$K$ walk on the [recursive quartet graph](RECURSIVE_QUARTETS.md), with $K=4$ for the physical model under study. At depth $d$, let $E_n$ count edges in the first $n$ addresses, including the all-zero seed. Each addition has a neighbor already present, as shown below. The independent cycle count is therefore $C_n=E_n-n+1$.

**Proposition.** For $n\ge2$, write the address of the added cell, $n-1$, as $p\,i^r$ with the longest possible final run of digit $i$. Let $j$ be the last digit of $p$, or zero if $p$ is empty. Then

$$\Delta C_n=C_n-C_{n-1}=i-\mathbf1_{j<i}.$$

**Proof.** The final digit has $i$ earlier neighbors within its smallest complete graph. At most one link to another such graph can be present, since a longer link requires a constant suffix preceded by a different digit. Its other endpoint has already appeared exactly when $j>i$. For an empty prefix there is no such link and $i>0$. Thus the new vertex has $i+\mathbf1_{j>i}$ earlier neighbors, always at least one. Subtract one for the added vertex to get the formula. ∎

The result is the zero-based position of $i$ in the sorted alphabet with $j$ deleted. Fix any prefix of length $\ell<d$. There are exactly $K-1$ allowed final runs of length $d-\ell$, one for each digit except $j$. Their positions are $0,\ldots,K-2$ exactly once. Every non-seed word occurs once in this construction.

$$
\sum_{n=2}^{K^d} t^{|p|}z^{\Delta C_n}
=\left(\sum_{\ell=0}^{d-1}K^\ell t^\ell\right)
 \left(\sum_{q=0}^{K-2}z^q\right).
$$

At $K=4,d=3$ the prefix grades have 1, 4 and 16 parents. Weight only the middle grade by $s$ to obtain $\mathcal D$. With unit weights $\mathcal D(1,1)=63$ counts additions and $\partial_z\mathcal D(1,1)=63$ counts the total new loops. The coefficients at $s=-1,0,1$ are 13, 17 and 21. Only $s=1$ counts all steps with positive unit weight. The equal coefficient identity uses no mass or spectral data.

## 2. Which two-loop addition completes a quartet?

Introduce $y$ when an addition completes a quartet, equivalently when its last digit is 3. At depth three, the root permits final digit 3 once, three of the four middle prefixes permit it, and twelve of the sixteen fine prefixes permit it. Thus

$$
\mathcal D(s,z,y)=(17+4s)(1+z)+[(4+s)+(13+3s)y]z^2.
$$

Setting $s=1$ splits the 21 two-loop steps into **5 incomplete and 16 complete**. For example, cell 15 has address 032. The preceding digit is 3, so the final 2 has position 2 in the list $(0,1,2)$. Cell 16 has address 033. The final 3 has position 2 in $(1,2,3)$. Both add two cycles. Only the second completes a quartet.

| New cycles | Steps | Filtered weight rises | Full weight rises |
|---|---:|---:|---:|
| 0 | 21 | 0 | 0 |
| 1 | 21 | 1 | 4 |
| 2, incomplete | 5 | 0 | 2 |
| 2, complete | 16 | 16 | 14 |

These comparisons use changes in the largest frequency-group weight of the [filtered](quartets-filtered.csv) and [full](quartets-full.csv) scans. In the filtered scan the incomplete additions at 15, 31, 47, 59 and 63 cells all lower the peak. The sign reversal between 15 and 16 rules out *any* function of the cycle increment alone as an exact predictor of the change.

## 3. From a count to the actual filtered weight

This part uses the same circular inputs as the previous scan. Take the filtered equal-end frequency $\lambda_+=-5.511594293834$ in model units. For $n\ge4$ write $D$ for the unsigned vertex-edge incidence matrix. Each column has a 1 at both ends of its edge. The graph is connected and contains a triangle, so $Q=DD^T$ is positive definite. The preceding [incidence proof](RECURSIVE_QUARTETS.md) identifies this frequency space with $\ker D$.

Let $h$ be the local operator, $A$ its four filtered port columns, $Y$ the normalized polar triplet and $S$ the four tetrahedral sign rows. Define $R=(h-\lambda_+I)^{-1}A$. Tetrahedral symmetry gives

$$R^TY=\kappa S,\qquad R^TR=gI+b\mathbf1\mathbf1^T.$$

Both identities are checked on the native matrices. A vector $u\in\ker D$ lifts to local fields $Rt_i$ where $t_i$ lists its incident edge values with zero on unused ports. The lifted norm squared is $2g\|u\|^2$, since each vertex sum vanishes and each edge occurs twice.

For each edge let $v_e=(\sqrt3/2)S_j h_i$, where $h_i$ is the local unit circular polarization of the endpoint with last digit $i$ and $j$ is its port label. The chosen frames give the same value at both ends. It has unit modulus within a quartet and vanishes on higher links. Consequently the two ends contribute coherently to the overlap. With $r=Dv$,

$$
P=I-D^T Q^{-1}D,\qquad
w_n=\frac{8|\kappa|^2}{3gn}\|Pv\|^2
=\frac{2w_4}{3n}\left[m_n-r^\dagger Q^{-1}r\right],
$$

where $w_4=4|\kappa|^2/g=0.992860907307$ comes from the single cell and $m_n=6\lfloor n/4\rfloor+\binom{n\bmod4}{2}$ counts the internal links. The overlap formula follows by multiplying the per-end overlap $2\kappa v_e/\sqrt{3n}$ by two, then dividing its squared projection by $2g$.

The geometry correction is the linear coefficient of a determinant polynomial,

$$
\frac{\det(Q+t rr^\dagger)}{\det Q}=1+t\,r^\dagger Q^{-1}r.
$$

The code checks this identity at positive and negative $t$. It computes all weights using matrices with at most 64 rows before reading the archived scans, which used up to 2,304 coordinates. The formula gives the weight at this specific frequency. Its being the largest weight in every archived filtered spectrum for $4\le n\le64$ is a numerical finding. Other frequencies dominate the smaller inputs.

Two consequences follow without fitting.

* At a completed quartet boundary, $r=0$ because each set of three internal phases sums to zero. Then $w_{4k}=w_4$. This explains why every completed group returns to the same filtered weight.
* Extending an old kernel vector by zero on the new links preserves all vertex constraints. Thus $n w_n$ cannot decrease. If no cycle is added and both sizes are at least four, the dimension stays fixed, so $w_n=(n-1)w_{n-1}/n$. The fall in the normalized weight is exactly dilution.

For example, $n w_n/w_4$ takes values $4,4,4,56/13,8$ at sizes 4 through 8. The graph correction separates a partial group from a completed one.

## 4. Shell differences are a separate polynomial

The [earlier shell rule](SIERPINSKI_COUNTS.md) gives the increments $2,6,12,8,22,32,44$ at the seven conventional closures. For layer $n$ and $M_0=0$,

$$
M_n-M_{n-1}=
\begin{cases}
n^2+n & 1\le n<4,\\
8 & n=4,\\
n^2-n+2 & n>4.
\end{cases}
$$

The next increment is 58, giving 184 as an extrapolation. The exceptional step at four is part of the assumed gate. The loop polynomial counts changes of graph dimension as cells are added. It has not derived the shell gate, binding energies or a frequency ratio. In particular the [prior scan](RECURSIVE_QUARTETS.md) did not give local peaks at the higher conventional shell positions.

## Verification

Run **python verify_delta_polynomial.py --plot** in this directory with NumPy, SciPy, SymPy and Matplotlib. The script checks independent word enumerations for $K=2,\ldots,7$ through depth 5, the existing four-child graph through depth 8, the symbolic coefficients, and both archived scans. The JSON records the checks and the CSV supplies the per-step results. Blank prediction fields at two and three cells indicate the domain restriction above.
