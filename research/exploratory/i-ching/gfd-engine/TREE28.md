# Can the four-child register measure a volume?

**Two orthogonal launches can deliver identical power on all 64 tiles and identical complex amplitudes at every parent.** Repeating one of those launches leaves the receiver records unchanged and kills the 21-volume. A separate experiment recovers the volume by interfering pairs of inputs.

## Which details survive registration?

Use the [Study 27](TRANSMISSION27.md) resolved periodic vacuum link at unit hopping and zero momentum. Its 64 by 64 chamber block is $A(t)$. In the six-line I Ching address register, group the bits into the physical digits $(f,c,u)$. Write $P_n$ for the projection onto means on $n$ equal contiguous prefixes. The normalized four-child rule is $a=(z_0+z_1+z_2+z_3)/2$.

Let $T=(I+R+R^2)/3$ average the simultaneous three-cycle of the nonzero labels. The [Yang Hui subset construction](singer27.py) gives the three column groups $Q_g$ of the orthonormal contrast matrix $Q$. Integer multiplication after clearing a denominator of 192 verifies

$$
Q_g Q_g^T = (P_{4^g}-P_{4^{g-1}})T,\qquad g=1,2,3.
$$

The ranks are 1, 4 and 16. For one received field the detail powers add by orthogonality. For 21 unit launches in the columns of $Q$, the projected transfer is $K=Q^T A Q$. At time 1 the total received powers in the three grades of $QK$ are 0.027147, 0.173174 and 0.435743. Reciprocity $K=K^T$ equates these totals with the column powers summed by input grade.

## Two probes through the simulated link

Fix a time with invertible $K$. Choose two real, orthonormal, finest-grade outputs. Use the normalized signed pattern $s=\chi/\sqrt{24}$ and $r=(Q_{:,5}-Q_{:,17})/\sqrt2$ in zero-based Singer order. Both are odd under swapping labels 1 and 2. The [link symmetries](CHANNEL27.md) preserve this odd part of the rotation-invariant space. In particular its outputs have zero constant component, so projection onto $Q$ loses nothing there. The signed line and its orthogonal complement are separately invariant.

Normalize $K^{-1}Q^Ts$ and $K^{-1}Q^Tr$ to get orthonormal inputs $x,y$. Then for some positive $a,b$,

$$
p_\pm=(x\pm i y)/\sqrt2,\qquad
A Q p_\pm=(a s\pm i b r)/\sqrt2.
$$

The two inputs are orthogonal. The outputs are conjugates, with equal power on every tile. All four-child sums vanish for both. At time 1 each receives power 0.04025522, while the squared norm of their difference is $6.076\times10^{-6}$. The largest site power discrepancy is below $2\times10^{-16}$ and every parent amplitude is below $3\times10^{-15}$ in this run.

Complete the pair to a unitary matrix $U$. The squared volume $|\det(KU)|^2$ equals $|\det K|^2$, about $2.383\times10^{-63}$. Replace the second launch by the first. The determinant vanishes because two columns coincide. Thus no function of those separate receiver records at a single time can return the squared volume for arbitrary launch sets. This construction uses the known transfer to prepare the probes. It leaves open access to launch labels, complex tile amplitudes, extra currents or time histories.

## A controlled reconstruction

The projector identity gives $QQ^T=(I-P_1)T$. Average each received field over the three address rotations, remove its global mean, then sum the remaining tile powers. This yields $p(v)=\|Kv\|^2$ for any launch $Qv$. Prescribe the relative phases of paired inputs. For each pair $i<j$ set $m=(p(e_i)+p(e_j))/2$. Polarization gives the complex Gram matrix $G=K^\dagger K$ from $21+2\binom{21}{2}=441$ unit probes,

$$
G_{ij} = p((e_i+e_j)/\sqrt2)-m
-i\left[p((e_i+i e_j)/\sqrt2)-m\right],\qquad G_{ii}=p(e_i).
$$

For input grade $J$ and all earlier grades $I$, remove the component already spanned by the earlier received columns. The residual Gram matrix is the Schur complement

$$
S_J=G_{JJ}-G_{JI}G_{II}^{-1}G_{IJ},\qquad
|\det K|^2=\det G=\prod_J\det S_J.
$$

The first block has no subtraction. The result follows by triangular block elimination with unit diagonal. For singular $K$, dependent columns already give zero volume. The experiment uses full-rank transfers throughout.

| Input grade size at time 1 | $\log_{10}\det G_{JJ}$ | $\log_{10}\det S_J$ |
|---:|---:|---:|
| 1 | −1.566284 | −1.566284 |
| 4 | −6.353236 | −6.616838 |
| 16 | −37.567646 | −54.439786 |
| Total | −45.487166 | −62.622908 |

Multiplying the individual column powers gives a log of −32.906130. Even keeping all overlaps within each grade overestimates the volume by a factor of about $1.37\times10^{17}$. The conditional product agrees with the singular-value calculation within $10^{-6}$ in base-ten logarithm at times 0.75, 1, 1.25, 1.5 and 2. This recovery requires controlled superpositions and a record of correlations between trials. The additive [registration rule](REGISTRATION.md) supplies neither operation on its own.

Run `OPENBLAS_NUM_THREADS=1 python -B tree28.py` for the exact projector checks, propagated probes and reconstruction.
