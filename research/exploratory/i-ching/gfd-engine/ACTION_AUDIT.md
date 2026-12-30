# What if we remove the transfer requirement?

Consider **all** periodic rays in the isolated linear cell with zero depth penalty. Fix the power and allow any period. Measure the chamber A power fraction over one return. Let $D$ be its maximum minus its minimum. No endpoints, signs, time scale or transfer fraction are prescribed. Require $D>0$ so the detector sees a change.

For the projective length $L$ in [the shortest exchange study](TRANSFER_OPT.md), the sharp bound is

$$ L\ge\pi D. $$

Only the signed Pascal pair attains equality, and every nontrivial mix of those two modes attains it on the first cycle. This supplies an independent test of the equality case at $D=1$. The normalization changes what is optimal.

| Objective over periodic rays with $D>0$ | Result |
|---|---|
| $L$ alone | Infimum zero. Arbitrarily small oscillations suffice. |
| $L/D$ | Minimum π. The signed plane is selected, with any nonzero contrast. |
| $L/D^2$ | Minimum π. Only the full signed exchange survives, up to time translation and phase. |

More generally $L/D^s$ has infimum zero for $s<1$ and minimum π at full exchange for every $s>1$. An exponent greater than one rewards large signals. This choice is an added objective. The [canonical action](STATIONARY.md) vanishes on all these linear solutions. None of these ratios is its value.

## Why the bound is universal

Take a normalized solution of $i\dot z=Hz$ for any finite Hermitian matrix and any orthogonal detector projector $P$. A ray return after $T$ implies that each occupied energy has the form $E_0+2\pi k/T$ with integer $k$. Combine any degenerate components and write $p_k$ for the power of the resulting unit direction $u_k$. Phase recurrence forces the integer spacings. There is no supplied period. Projective speed is the standard deviation of energy, giving

$$L=2\pi\sqrt{\operatorname{Var}(k)},\qquad
\operatorname{Var}(k)=\sum_{j<k}p_j p_k (k-j)^2.$$

Let $x,y$ be the unit states at the detector maximum and minimum, separated by time $t$. The difference $xx^\dagger-yy^\dagger$ has two possibly nonzero eigenvalues $\pm\sqrt{1-|x^\dagger y|^2}$ by its rank, trace and trace of its square. Its trace against $P$ is at most the positive one. Therefore

$$
D^2\le 1-|x^\dagger y|^2
=4\sum_{j<k}p_jp_k\sin^2(\pi(k-j)t/T)
\le4\sum_{j<k}p_jp_k(k-j)^2.
$$

For equality all occupied pairs must have unit gap in integer labels. Hence exactly two directions $u,v$ occur and $T$ is the first return. If the second direction has power $0<p<1$, the detector signal is sinusoidal with range

$$D=4\sqrt{p(1-p)}\,|u^\dagger P v|.$$

Since $R=2P-I$ preserves norm and $u^\dagger v=0$, equality is equivalent to $|u^\dagger Rv|=1$. After a phase choice $v=Ru$. This argument uses neither a GFD ansatz nor an imposed visit to the opposite chamber.

## What is specific to this matrix?

Use $P$ on the first 64 of the 132 coordinates. The other chamber and all four origins lie in the complement. If $u,v=Ru$ are both eigenvectors of $H$, then $u$ and $v$ are simultaneous eigenvectors of $H$ and $K=RHR$. Both are killed by $CH^j$ for every $j\ge0$, where $C=HK-KH$.

Stacking these constraints up to $j=0,1,2$ gives ranks **84, 118, 130** modulo 1009 after clearing denominators. Thus at most two independent complex vectors survive. Two exact independent witnesses are the chamber-even and chamber-odd columns

$$ u=(\chi,\chi,0)/\sqrt{48},\qquad v=(\chi,-\chi,0)/\sqrt{48}. $$

Here $\chi$ is the orientation of the 24 distinct-digit I Ching words with Yang Hui multiplicity 105. The native matrix gives energies 1 and 5 respectively and $Ru=v$. Distinct energies force these directions in every saturating pair. All four origins and all other modes are excluded by the calculation. In this plane $D=2\sqrt{p(1-p)}$ and $L=\pi D$. As $p$ approaches zero the length goes to zero while every orbit still returns. At $p=1/2$ the detector spans the entire unit interval.

Run `python -B action_audit.py` for the exact rank certificate, 250 numerical harmonic and detector checks, and six return integrations using consecutive power extrema. For $p=0.1$ the measured $(D,L)$ is $(0.6,1.884955592)$. For $p=0.5$ it is $(1,3.141592654)$. The bound applies to autonomous linear unitary dynamics. Nonlinear trajectories need a separate argument.
