# Why does the central square read parity?

**The signed sum of the four physical currents factors exactly into a difference of two binary parities and an amplitude that depends on time and input weight.** This holds at every regular time for the synchronized four-leaf preparation. The magnitude of this sum can separate odd and even words when both odd amplitudes are large enough. Direction can reverse without changing parity.

## Which four edges?

Start with the [six-line and Yang Hui preparation](RELAY21.md). At the center let $S$ exchange tetrahedral labels 0 and 1, and $U$ exchange 2 and 3. A tile is fixed by $U$ if its three address digits all lie in $\{0,1\}$. A tile fixed by $S$ uses only $\{2,3\}$. There are 16 of each across both chambers. Exhaustively checking the central Hamiltonian, exactly eight edges connect these sets. They form two disjoint four-edge squares with every coupling equal to $-2$.

| Square | Ordered indices | Ordered chamber and tile |
|---|---|---|
| First | 1, 107, 20, 126 | A001, B223, A110, B332 |
| Chamber exchange | 65, 43, 84, 62 | B001, A223, B110, A332 |

The count refers only to edges between those fixed sets. For either square with ordered amplitudes $(a,b,c,d)$, write $L=a-c$, $Q=b-d$. Summing the normalized currents around it gives

$$
C=\frac46\operatorname{Im}(\bar a b+\bar b c+\bar c d+\bar d a)
=\frac46\operatorname{Im}(\bar L Q).
$$

The factor six is the total launch power. This oriented sum can be nonzero while individual currents oppose each other. A directed loop requires all four currents to share a sign.

## Two independent binary comparisons

Let $b_0,b_1,b_2,b_3$ be the input bits from the right at sites 11, 12, 14 and 15, and let $k$ count the ones. Define

$$
R=b_0+b_1-b_2-b_3,\qquad D=b_0-b_1+b_2-b_3,
$$

$$
RD=(b_0-b_3)^2-(b_1-b_2)^2
=(b_0\oplus b_3)-(b_1\oplus b_2).
$$

These are comparisons of **diagonally opposite inputs** in the two-by-two arrangement. Their difference vanishes exactly when $k$ is even. It takes values $+1,-1$ for odd words.

For a word $w$, the signed launch gives $x(Sw)=-Sx(w)$ and $x(Uw)=-Ux(w)$ for the central field $x$ by equivariance. Under $S$ the two $U$-fixed vertices exchange and the two $S$-fixed vertices remain in place. Hence $L$ is unchanged and $Q$ reverses sign as functions of the word. Under $U$ the roles reverse. Thus $L,Q$ transform like $R,D$ respectively.

If an even word is fixed by $S$ or $U$, one difference is zero. An even word fixed by $SU$ has both differences zero. These cases cover every even word. The four weight-one words are one orbit and the four weight-three words are another. Within each orbit, both $C$ and $RD$ flip sign under either generator. Consequently

$$
C_w(t)=RD\,F_k(t),\qquad
F_1=C_{0001},\quad F_3=C_{0111},
$$

where the even envelopes can be set to zero. For a linear propagator the field is affine in the four bits. The only affine functions with the two transformation laws of $L,Q$ are multiples of $R,D$, respectively. Thus **the linear control has $F_1=F_3$ for all times**. The nonlinear equations can separate them.

At time 8.25 on 17 cells the first square has $F_1=-0.000510692$ and $F_3=-0.000595671$. The linear control gives $-0.000849330$ for both. The gap between the two nonlinear envelopes diagnoses information retained beyond the single parity answer.

## Exact onset

Set $M=18H$ and $v=4z(0)$. Both are integral. For each difference, the following table gives the projected integer power $(M^nv)_i-(M^nv)_j$, with all lower signed orders zero.

| Difference | First path length | $n$ | Integer difference |
|---|---:|---:|---:|
| 1 minus 20 | 6 | 6 | $309049344 R$ |
| 107 minus 126 | 5 | 5 | $-4852224 D$ |
| 65 minus 84 | 7 | 8 | $-226385362944 R$ |
| 43 minus 62 | 7 | 7 | $3627970560 D$ |

First path lengths follow by replacing $M,v$ with their entrywise absolute values. Multiply each final column by $(-it)^n/(4\cdot18^n n!)$ to obtain the leading term. For the first square this gives $L=-(23/7290)Rt^6+O(t^7)$ and $Q=(13i/2430)Dt^5+O(t^6)$.

The contact force is a locally Lipschitz diagonal multiplier along the trajectory. At minimum path length every step must move to another coordinate, so no diagonal insertion contributes. For 65 minus 84 the seven-step term cancels. At order eight a single contact insertion can contribute its value at launch. Only the initial support has nonzero contact multiplier, uniformly $g/3$. A shortest seven-step path cannot revisit that support, as the remaining path would then be shorter than seven. The sole possible insertion therefore multiplies the canceled seven-step contribution by a common factor. Time variation adds at least one further order. This proves that the table also gives the stated native leading terms.

Combining the two differences in each square gives the following normalized current sums, valid for either contact setting as $t\to0^+$.

$$
C_{\mathrm{first}}=-\frac{299}{26572050}RD\,t^{11}+O(t^{12}),\qquad
C_{\mathrm{exchange}}=-\frac{13}{520812180}RD\,t^{15}+O(t^{16}).
$$

Run **OPENBLAS_NUM_THREADS=1 python -B onset22.py**. The checks cover all words on 17, 41 and 83 cells for the integer powers, control the integer range and verify both squares. A linear matrix exponential and independent nonlinear integrations check the symmetry identities, the short-time estimates and both odd amplitudes at time 8.25 on 17 cells.
