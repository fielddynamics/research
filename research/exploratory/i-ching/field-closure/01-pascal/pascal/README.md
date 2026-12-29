# Pascal weights under recursive tetrahedral refinement

The 24 innermost cells maximize the odd multinomial coefficient at every depth from three onward. Their centers approach the 12 buried contacts in the TetB atlas. A radial formula for the coefficients fails at depth four. Normalizing the coefficients yields a precise limiting distribution, conditional on a choice of weights.

## From the original atlas to arbitrary depth

Use the [TetB coordinates](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/exploratory/i-ching/tetb-coordinates/README.md) and the [Pascal synthesis](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/exploratory/i-ching/pascal-synthesis/README.md). Extending the three paired digits to a word of length $n$ is a modern geometric construction. Set $M=2^n-1$. The four corners $v_i$ are $(+++),(+--),(-+-),(--+)$ with coordinates $\pm1$. For $w=(d_1,\ldots,d_n)$ define

$$
 e_i=\sum_{d_j=i}2^{n-j},\qquad
 p_n=2^{-n}\sum_i e_i v_i,\qquad
 C(w)=\frac{M!}{\prod_i e_i!}.
$$

Modulo two, $(\sum_i x_i)^M=\prod_{b=0}^{n-1}(\sum_i x_i^{2^b})$. Each bit has exactly one destination, and its destination can be recovered from the four exponents. The $4^n$ words therefore give precisely all odd coefficients, counted by monomial. Appending a digit $d$ replaces $e$ by $2e+\mathbf e_d$. The corner Gram matrix is $4I-J$, so

$$
4^n \|p_n\|^2=4\sum_i e_i^2-M^2.
$$

This identity is invariant under corner permutations. Arbitrary changes of the physical weights assigned to the scales require a fresh derivation.

## Extremal theorem

For $n\ge3$ write $h=2^{n-3}$. The largest one, two and three bins contain at least $4h,6h,7h$ in total, respectively. Indeed the largest $k$ bit weights occur in at most $k$ bins. Every sorted exponent vector thus majorizes

$$
 e_*=(4h,2h,h,h-1).
$$

This vector is attainable. Strict convexity of $x^2$ and $\log\Gamma(x+1)$ gives the unique minimum of the squared radius and maximum of $C$ up to permutations. All four entries differ. The 24 words are $ijk\ell\ldots\ell$, with $i,j,k,\ell$ distinct and $n-3$ final copies of $\ell$. Their minimum squared radius is

$$
r_{\min}^2=\frac{24h^2+8h+3}{64h^2}.
$$

Each has center $P_{ij}-v_\ell/(8h)$ with

$$
 P_{ij}=(4v_i+2v_j+v_k+v_\ell)/8=(3v_i+v_j)/8.
$$

Swapping $k,\ell$ identifies the two approaches to the same contact. The 12 distinct $P_{ij}$ coincide exactly with the 12 interior vertices in the depth-three contact table. Their squared radius is $3/8$. At depth three the maximum coefficient is 105, at depth four it is 675675.

## A decisive depth-four control

The depth-three five-way match of coefficient and radius splits into 15 shapes, 13 radii and 14 coefficients at depth four.

| Sorted exponents | $256r^2$ | Coefficient |
|---|---:|---:|
| 8,6,1,0 | 179 | 45045 |
| 9,4,2,0 | 179 | 75075 |
| 8,7,0,0 | 227 | 6435 |
| 10,4,1,0 | 243 | 15015 |
| 11,4,0,0 | 323 | 1365 |
| 12,2,1,0 | 371 | 1365 |

The first pair refutes a single-valued radial law, the second reverses the proposed monotone ordering, and the third shows that a coefficient need not determine the radius. A shell average would require a prescription for averaging.

## What distribution does the counting select?

Consider $\mu_n=\sum_w C(w)\delta_{p_n(w)}/\sum_w C(w)$. The choice to weight cells by their raw multiplicity is an additional hypothesis. It has a sharp prediction,

$$
\mu_n\ \Longrightarrow\ \frac1{12}\sum_{i\ne j}\delta_{P_{ij}}.
$$

**Proof.** Uniform Stirling bounds give $\log C=M H(e/M)+O(\log M)$ with $H$ Shannon entropy using natural logarithms. Every subsequential limit of the sorted proportions majorizes $q=(1/2,1/4,1/8,1/8)$. Strict concavity gives a unique entropy maximum at $q$. By compactness there is a strictly positive entropy gap outside any fixed neighborhood of its permutations, for sufficiently large $n$. The $4^n=(M+1)^2$ available words cannot overcome that exponential suppression, since $e_*/M$ approaches $q$. Symmetry makes all 12 limiting weights equal.

| Measure on depth $n$ | Mean squared radius | Limit |
|---|---:|---:|
| Equal weights for all words | $1-4^{-n}$ | $1$ |
| Full unrestricted multinomial expansion with multiplicities | $3M/4^n$ | $0$ |
| Odd monomials with multiplicities | Finite sum under $\mu_n$ | $3/8$ |

The first two identities follow by adding independent, mean-zero corner vectors with squared length three, once per dyadic bit or once per unit in $M$. Under $\mu_n$ the probability of the first two digits being equal changes from $1/10$ at depth two to $11/410$ at depth three. Those finite measures therefore fail exact consistency when one discards a final digit. Any interpretation as conserved mass across refinement needs a redistribution rule. No force law, material density or microscopic energy follows solely from the counting.

## Finer prediction near one contact

The mass converges to 12 points even though the **fraction on the 24 maximizing cells tends to zero**. The approach is anisotropic. Given a distinct prefix $ij$, choose either ordering of $k,\ell$ for the other labels. With $G$ a standard real normal random variable,

$$
4\sqrt h\,(p_n-P_{ij})\ \Longrightarrow\ G\,\frac{v_k-v_\ell}{\sqrt8}.
$$

The spread is tangent to the sphere at the contact. The leading squared displacement has mean $1/(16h)$. These predictions use the raw weights above.

**Derivation.** Write $e_i=4h+u$, $e_j=2h+v$, $t=u+v$, $N=2h-1-t$ and $e_k=x$, $e_\ell=N-x$. Nonnegative $u,v$ have disjoint binary bits, $t<2h$. The allowed $x$ are exactly those with no bit in common with $t$. Let $K$ be binomial with parameters $N,1/2$. Divide the sum of multiplicities for each $u,v$ by the sum for $u=v=0$,

$$
 B=\frac{M!\,2^{2h-1}}{(4h)!(2h)!(2h-1)!}.
$$

The resulting ratio is

$$
\frac{(2h-1)!\,(4h)!\,(2h)!}{N!\,(4h+u)!\,(2h+v)!}\,2^{-t}
\Pr(K\ \text{has no bit in common with }t)
\ \le\ 4^{-u}2^{-v}.
$$

For fixed $u,v$, the probability tends to $2^{-\operatorname{popcount}(t)}$. Indeed, modulo any fixed power of two above $t$ the binomial becomes uniform, even jointly with the centered and scaled Gaussian limit. For a modulus $m$, the nonzero Fourier modes of that joint characteristic function have magnitudes $|\cos(\pi j/m+s/\sqrt N)|^N\to0$ for $1\le j<m$ and fixed $s$. Mode zero gives the ordinary binomial limit. Conditioning on the allowed residues thus preserves this limit.

The summable bound makes $u,v$ tight and allows passage to the limit term by term. The normalizer for prefix $ij$ divided by $B$ tends to

$$
 A=\prod_{b=1,2,4,8,\ldots}\big[1+(4^{-b}+2^{-b})/2\big]
 \simeq1.645864885.
$$

Each bit may be unused, assigned to $u$, or assigned to $v$. The two maxima for a fixed prefix have total mass relative to $B$ equal to $2\binom{2h-1}{h}/2^{2h-1}$. Repeated leading letters are exponentially suppressed by the entropy gap since a single bin then holds at least $6h$. Consequently the global maximum-cell share is asymptotic to $2/(A\sqrt{\pi h})\simeq0.6855843/\sqrt h$.

Finally $8h(p_n-P_{ij})$ equals $(K-N/2)(v_k-v_\ell)$ plus terms bounded by a constant times $1+t$. Here $K$ has the stated residue restriction. This gives the displayed Gaussian. The second moment converges as well. For each fixed $t$ the unrestricted scaled binomial has bounded fourth moment and the conditioning probability has positive limit. Across $u,v$, dropping the residue indicator in the unnormalized second moment gives a summable bound proportional to $(1+t)^2 4^{-u}2^{-v}$.

## Verification and sources

Run **python3 -B verify.py** with Python 3.10+ and the two adjacent CSV extracts. Full results are in [checks.txt](checks.txt). The script enumerates the complete multinomial layer through depth five, every tetrahedral shape through depth nine, and the conditional profile through depth fourteen. For $t\ge48$ the omitted total divided by $B$ is bounded by $4\cdot2^{-48}$ by summing the geometric majorant. The finite checks support the derivations and do not test a physical mechanism.

- [reference64.csv](reference64.csv) contains selected columns from the [published concordance](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/exploratory/i-ching/pascal-synthesis/concordance.csv).
- [contacts12.csv](contacts12.csv) retains the 12 interior rows of the [published contact table](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/exploratory/i-ching/tetb-coordinates/contacts.csv).
