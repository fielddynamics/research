# Feedback tests for the two chambers

[Wiring](README.md) · [Single-chamber constitutive law](../constitutive/) · [Ranks](check.txt) · [Signed measurements](signed.txt)

## What the coupling polynomial measures

With a fixed grade adjustment $s$, the small fractional intensity dial $\epsilon$ on the diagonal circuit gives a multiplier $(1+\epsilon)^{17}(1+s\epsilon)^4$. Its derivative at zero is $\operatorname{tr}(E+sD)=17+4s$. The signed response, same-side projection and transparent reference have traces 13, 17 and 21 and ranks 21, 17 and 21. The squared amplitude trace is $17+4s^2$. Thus a rank of 9 or 11 does not contradict the coupling polynomial. These are different observables.

For a fixed operator transported by conjugation, $\operatorname{tr}(H^n S H^{-n})=13$. After one shift the original four middle stations all carry positive signs and four other stations carry negative signs. Replacing only the middle coefficient while treating the outer weights as fixed would miss that change.

## Rank loss in one chamber

Write $D=D_2$, $E=I-D$, $S=I-2D$. The images of the powers of $T_0=CEM$ are nested. Their dimensions are $21,17,13,10,9,9$ through step five. Equality at steps four and five implies stabilization. The orthogonal complement of the three transported middle grades is given by

$$
P_9=I-\sum_{j=0}^2 H^j D H^{-j},\qquad H=C^7.
$$

The supports removed are $\{1,4,14,16\}$, $\{0,2,8,11\}$ and $\{7,9,15,18\}$. The remaining indices are $3,5,6,10,12,13,17,19,20$. For a basis matrix $Y$ of the stable image, the projection $P_9Y$ has rank 5. The intersection of the stable image with the complement is computed as $Y\ker((I-P_9)Y)$ and is spanned by

$$
104e_{10}-330e_{12}-169e_{13}-91e_{19}-169e_{20}.
$$

Thus the two nine-dimensional spaces meet in one dimension and span seventeen. The stable image contains no individual coordinate axis of that complement.

## Identical propagation in both leads

Return both outgoing leads to identical junctions. Use shift $L=C$ or $H$ and bond $N=M$ or $I$. In these cases $N$ commutes with $D$ and is invertible. The junction is the low-frequency limit of the [spring model](../../response-law/response.md). Direct multiplication with the normalized two-chamber Hadamard matrix $Q$ gives

$$
W=\begin{pmatrix}LEN&LDN\\LDN&LEN\end{pmatrix},
\quad QWQ^T=\operatorname{diag}(LN,LSN),
\quad W^TW=\operatorname{diag}(N^TN,N^TN).
$$

The common and difference channels are separately invariant. A pure difference launch stays there. A nonzero in-phase signal cannot arise from a purely opposite launch. For $N=M$ all singular values on contrasts are at most $5/9$, so sustained nonzero amplitude requires additional physics.

Launch the 21 directions in chamber A. At step $n$ the returned maps in chambers A and B are $((LN)^n\pm(LSN)^n)/2$. Their stacked rank remains 21. Separate ranks need not add to 21.

| Steps 0 through 7 | Same-side ranks | Other-side ranks |
|---|---|---|
| $C,M$ | 21 17 13 11 13 17 19 21 | 0 4 8 10 12 16 20 21 |
| $C,I$ | 21 17 13 11 11 11 11 13 | 0 4 8 10 10 10 10 8 |
| $H,I$ | 21 17 13 9 13 17 21 17 | 0 4 8 12 8 4 0 4 |
| $H,M$ | 21 17 13 11 13 17 21 21 | 0 4 8 12 12 14 16 18 |

For $H,I$, $(HS)^3=2P_9-I$ since the three transported sign masks have disjoint supports. Thus $(HS)^6=I$ and $W^6=I$. For $C,M$, full output ranks at every step 7 through 63 are certified by reduction modulo 1000003 after clearing denominators. This finite check alone says nothing about later steps.

## Alternative fixed signed detector

For a different experiment let $Y_n=W^n[I,0]^T$ in block-column notation and $N_-= \operatorname{diag}(D,0)$. Weight the accessible directions equally. The derivative of $\log\det(Y_n^T[I+\epsilon(I-2N_-)]Y_n)$ at zero is

$$
21-2\operatorname{tr}((Y_n^TY_n)^{-1}Y_n^TN_-Y_n).
$$

This detector weights four fixed stations in the launched chamber negatively. It does not keep all outer input slopes fixed after propagation, as [modes.py](modes.py) verifies. For $H,I$ it gives $13,13,13,21,21,21$ periodically with mean 17. With $C,M$ it starts $13,13,15,38996/2321$ and gives approximately 16.443676, 16.515602 and 16.462997 at steps 7, 14 and 21. See [all samples](signed.txt). The [three-port experiment](cycle.md) specifies a separate physical readout.
