# Three sweeps on the 456 even-even neutron gaps

The [chamber follow-up](SIDE_COMPETITION.md) tests how an occupied lateral tile changes the cost of loading its neighbors and whether either neighbor is selected.

**Research result.** There are two distinct closure patterns. Completing four leaves at a time makes the third grade invisible in post-alpha comparisons at fixed mass. Filling the three rotating sides together gives an exact period-three correction to the total projected norm. Neither rule explains the measured tin–tellurium gap contrast at the proposed normalization.

![Changes in pair error and upper limits on the tin–tellurium contrast](three-sweeps.png)

[Verifier](verify_three_sweeps.py) · [All 456 centers by grade](three-sweeps.csv) · [All fill variants and scores](three-sweeps.json) · [Earlier occupancy tests](ALPHA_ISOBARS.md)

## What the rotation counts

Write an address as $(i,j,k)$ with digits in $\{0,1,2,3\}$. Let $R$ act on **all three digits together**, fixing 0 and cycling $1\to2\to3\to1$. Let $Q=(I+R+R^2)/3$ and let $E_s$ replace each aligned block of $s$ entries with its average. The three invariant contrast projectors, coarse to fine, are

$$
P_1=Q(E_{16}-E_{64}),\qquad P_2=Q(E_4-E_{16}),\qquad P_3=Q(I-E_4).
$$

Their ranks are 1, 4 and 16. They are mutually orthogonal and sum to $Q-E_{64}$. The DC term here is a signed occupancy mean. Interpreting it as gravitational mass requires a separate source law.

The Walsh transform $H_{64}=H_4\otimes H_4\otimes H_4$ admits these grades by grouping frequencies according to the last nonzero digit. The three tensor stages commute. Changing the order in which the stages are evaluated leaves the final transform unchanged. A rotational **fill** changes which entries are occupied before the read.

There is a subtlety about one contrast per parent. With $m=1,4,16$ parents, only the all-zero prefix stays fixed. It contributes one invariant out of its three contrasts. The other parents form $(m-1)/3$ triples. Choose any three-component contrast on the first parent of a triple. Simultaneous rotation determines its copies on the other two. This gives $1+3(m-1)/3=m$ invariant dimensions. Averaging the three lateral children independently at every parent has the same ranks but generally selects different directions. The verifier also scores that local rule using the unit-normalized direction $(3,-1,-1,-1)/\sqrt{12}$ at each parent.

## Two fill rules with exact consequences

### Complete each four-child block before starting another

For the even-even post-alpha ledger let $d=|N-Z|$. Every completed four-block has zero fine contrast. If $d=4q+2$, precisely one block contains a pair. After removing the block mean its entries are two $+1/2$ and two $-1/2$, up to overall sign. Its squared norm is one.

* At a moving parent, the three rotated copies have disjoint supports. Their average has squared norm $1/3$.
* At the fixed parent the three rotated half-filled patterns are mutually orthogonal, again giving $1/3$.

Consequently, for **any** block order and any choice of the two leaves in the partial block,

$$
\|P_3 b\|^2=\tfrac13\mathbf1_{d\equiv2\ ({\rm mod}\ 4)}.
$$

Since $d\equiv A\pmod4$ for these even-even nuclei, the energy $h_3=DA\|P_3 b\|^2$ depends only on $A$. Its gap contribution is $+2DA/3$ at $A\equiv2$ and $-2DA/3$ at $A\equiv0$ modulo four. **Grade 3 can shift a gap while contributing exactly zero to every same-mass gap difference.** Changing its constant weight cannot change this conclusion.

For the flat serial walk, put $z=Z\bmod64$, $n=N\bmod64$ and $c(t)=\mathbf1_{t\equiv2\ ({\rm mod}\ 4)}$. Then $\|P_3 b\|^2=(c(z)+c(n))\mathbf1_{z\ne n}/3$. Equal remainders cancel. Distinct partial parents have either disjoint orbits or orthogonal rotated half-block patterns. The script checks all 1,024 even remainder pairs.

### Visit the three lateral children in rotation

Start with child zero and recurse. On the remaining three sides take the next suffix $u$ and visit $(1,u),(2,Ru),(3,R^2u)$ in succession. Apply the same rule to the inner levels. This is one explicit interpretation of rotational filling. It starts with the fixed address and then fills 21 whole rotation orbits. For a **single binary prefix** of length $d$, at most one triple is partial. Averaging a partial triple with one or two occupied leaves loses squared norm $2/3$. Subtracting the DC component gives

$$
\boxed{\|(Q-E_{64})b_d\|^2=d-\frac{d^2}{64}
-\frac23\mathbf1_{d>0,\ d\not\equiv1\ ({\rm mod}\ 3)}}.
$$

The loss from rotational averaging vanishes at $d=1,4,7,\ldots,64$. The total contrast can still be large there. The three-step modulation follows from orbit length, whereas the three Walsh stages follow from tree depth. The formula holds at all 65 prefix lengths. It does not apply directly to a difference of two nonempty prefixes.

## Data and scores

Use the [Proof 28 common AME2020 sample](../../proofs/isobar-error-floor/) of 2,081 bindings through $A=208$. Compute $\Delta_{2n}=S_{2n}(Z,N)-S_{2n}(Z,N+2)=2B(Z,N)-B(Z,N-2)-B(Z,N+2)$ at all 456 eligible even-even centers. For a grade set $J$ apply the same second difference to

$$
h_J=DA\sum_{j\in J}\|P_j b\|^2,\qquad
D=\frac{(\sqrt5-2)17^2}{2\cdot13\cdot192\cdot21}.
$$

We retain the [original numerical MeV convention](README.md#nuclear-test-with-the-bulk-envelope-eliminated) without fitting a scale or a sign. The energy unit is assumed. The two ledgers are the [flat and post-alpha rules](ALPHA_ISOBARS.md#pure-isobar-differences). The CSV records corrections to the gaps before adding any bulk term.

The **floor** is the smallest possible mean absolute error over 456 gaps when a separate common gap offset at each of the 95 mass numbers is allowed. It uses the median residual at each mass. The **pair MAE** compares all 933 unordered same-mass gap differences directly. Any $g(A)$ cancels. The comparisons share nuclei. These scores do not evaluate one particular choice of bulk curve.

| Serial correction | Post-alpha floor | Post-alpha pair MAE | Flat floor | Flat pair MAE |
|---|---:|---:|---:|---:|
| Mass alone | 0.513333 | 0.790643 | 0.513333 | 0.790643 |
| Grade 1 | 0.524085 | 0.812397 | 0.517337 | 0.799044 |
| Grade 2 | 0.520755 | 0.803232 | 0.520028 | 0.804905 |
| Grade 3 | 0.513333 | 0.790643 | 0.523746 | 0.808125 |
| Grades 2 + 3 | 0.520755 | 0.803232 | 0.517993 | 0.800414 |
| All three | 0.527307 | 0.816640 | 0.521098 | 0.806089 |

All values are in MeV. Dropping Grade 1 helps relative to all three, but Grade 1 varies among isobars. The evidence does not identify it with a term already in $g(A)$.

For each ledger the script scores all eight subsets, including the empty set, on 16 one-leaf schedules, three whole-block schedules and the independent local read. The one-leaf schedules independently choose at the outer and inner levels among serial, parallel with the same suffix, forward with $R$ and backward with $R^{-1}$. The three whole-block schedules rotate at the outer level after four leaves. These are sensitivity tests.

* For the post-alpha forward walk at both levels, Grade 3 gives **+0.124301 MeV** for Sn-132 minus Te-132. Grade 2 contributes −0.296110 MeV, and the three grades together give −0.172026 MeV against the observed **+6.037450 MeV**. Pair MAE is 0.824955 MeV for all three. The independent local read gives 0.844708 MeV in serial order.
* No tested variant lowers the full pair MAE below 0.790643 MeV. Some narrower metrics do improve slightly. Flat serial Grade 3 reduces pair RMS from 1.611953 to 1.604077 MeV. With the flat inner forward walk, Grade 3 lowers the floor on 156 centers sharing a mass with both magic and nonmagic neutron counts from 0.975097 to 0.970913 MeV. These are exploratory comparisons across multiple variants.


## A ceiling independent of the three grade choices

Keep either serial occupancy rule, any common permutation of its addresses, the coefficient $D$ and a single quadratic response $h=DA\,b^\top K b$ shared by the six nuclei. Suppose $K$ is symmetric, $K\mathbf1=0$ and $0\preceq K\preceq I$. This includes every subset of the grades and any fixed reweighting between zero and one. A common permutation can be absorbed into $K$.

Center each ledger as $v=b-\bar b\mathbf1$ and write $F(Z,N)=DA\,vv^\top$. Take the same neutron second difference of these matrices, then subtract Te from Sn,

$$
M=\Delta_{2n}F(50,82)-\Delta_{2n}F(52,80).
$$

The target prediction is $\operatorname{tr}(KM)$. In an eigenbasis of $M$, the diagonal entries of $K$ lie between zero and one. Thus the maximum is exactly the sum of positive eigenvalues of $M$, attained by projecting onto its positive eigenspace. Since $M\mathbf1=0$, this projector annihilates the mean.

| Occupancy | Maximum from eigenvalues (MeV) | Conservative upper bound (MeV, rounded up) |
|---|---:|---:|
| Post-alpha | 1.161835 | 1.529 |
| Flat | 1.372155 | 1.855 |
| AME2020 target | 6.037450 | |

The conservative check avoids numerical eigenspaces. Write $M=(D/4096)T$ with integer $T$. Its rank is at most five. The post-alpha inputs repeat the excess 30, while the flat vectors obey $b_{50,80}+b_{52,82}=b_{50,82}+b_{52,80}$. By Cauchy–Schwarz,

$$
\sum_{\lambda_i(M)>0}\lambda_i(M)
\le\frac{D}{8192}\left(\operatorname{tr}T+\sqrt{5\operatorname{tr}(T^2)}\right).
$$

Both integer traces are 4096. The traces of $T^2$ are 73,984,251,002,880 and 108,909,213,777,920 respectively. This bound allows a wider class of operators than the [earlier all-grades ordering bound](README.md#a-sharper-bound-on-the-neutron-gap-contrast-for-a-common-walk).

This limits a fixed normalized quadratic response. A change in energy normalization, a core-dependent state or a phase-dependent interaction falls outside the bound. A useful next test would specify how an already occupied core changes the response to a new three-entry orbit, then predict the six Sn and Te bindings before taking differences. Relabeling the addresses of all six nuclei together cannot supply the missing signal.

## Reproduction

Run from the repository root with NumPy, SciPy, SymPy and Matplotlib installed.

~~~sh
cd research/isobar-contrast
OPENBLAS_NUM_THREADS=1 python verify_three_sweeps.py --json three-sweeps.json --csv three-sweeps.csv --figure three-sweeps.png
~~~

The script checks input hashes, the tensor factorization, integer projector identities, partial-block norms, the rotation formula and the published mass-only floors. The JSON includes the mixed-shell floor, pair RMS and signed Sn–Te contrast for each test.
