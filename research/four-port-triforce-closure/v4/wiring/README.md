# Can the junction select its own wiring?

**Two differences can be recovered without using the target numbers.** On the three stations selected by the Chapter 6 flag, the tensor bond treats 7 and 14 alike on the diagonal. The junction stiffness treats 0 and 7 alike. Thus station 7 is the shared reference for two balanced measurements defined below. The equations do not require the chambers to implement those measurements. In fact one of the two signals is invisible to the specified spring force.

[Three-port recurrence and spectral obstruction](cycle.md) · [Feedback, ranks and signed measurements](feedback.md) · [Original boundary model](../../response-law/response.md) · [Chapter 5 seed](../../torsion-line/)

## 1. Identify the three signals before choosing a detector

Use the real orthonormal basis $h_i/\sqrt{192}$ from [model.py](../model.py), zero-based indices, $Ce_i=e_{i+1\bmod21}$ and $H=C^7$. The seven orbits are $(j,j+7,j+14)$ for $0\le j<7$. The only orbit that meets all three grades is the orbit through the sole first-grade station. Write $P$ for extraction of those three coordinates in cyclic order.

| Signal | Station | Frequency up to field scale | Grade | Chapter 5 coefficient |
|---|---:|---|---|---:|
| $p$ | 0 | 100 | $D_1$ | 0 |
| $q$ | 7 | 101 | $D_3$ | 1 |
| $r$ | 14 | 110 | $D_2$ | 1 |

The requirement to sample one station per grade is a selection criterion. It picks an orbit uniquely once the flag and transport are given. The single four-port overlap matrix alone has no station labels. In what follows we derive candidate edges before using the last column.

## 2. Two different ways to reject a common offset

Let $J_4=\mathbf1\mathbf1^T/4$ and use the reflected bond

$$
F=\frac19\begin{pmatrix}
6&1&1&1\\1&4&2&2\\1&2&4&2\\1&2&2&4
\end{pmatrix}.
$$

Restrict $M=F^{\otimes3}$ and $K=I_4\otimes(I_4-F)\otimes J_4$ to the 21 contrasts. These represent amplitude transport and junction stiffness respectively. For a drive supported on the selected triple, the same three output coordinates are

$$
m=PMP^T=\tfrac1{81}\operatorname{diag}(45,11,11),\qquad
k=PKP^T=\tfrac13\operatorname{diag}(0,0,2).
$$

For example a station with $j$ occupied digits has diagonal amplitude $(3^j+2)/9^j$ from the three Walsh representatives. The occupied digit sets here differ, so mutual off-diagonal entries vanish. The stiffness annihilates the first and third grades. At 14 the middle digit has Walsh diagonal $1/3$ in $F$, giving $1-1/3=2/3$.

**Balanced measurement criterion.** A real row $l$ rejects a uniform input offset on the triple both before and after the indicated operation $A$ if

$$
l\mathbf1=0,\qquad l A\mathbf1=0.
$$

This is a proposed measurement principle. The uniform offset on three contrast coefficients is distinct from the constant mode on 64 addresses. For either matrix the two constraint vectors are independent. Their orthogonal complement has dimension one. Solving gives

$$
\begin{aligned}
l_m &\propto (0,-1,1),& a&=r-q,\\
l_k &\propto (1,-1,0),& b&=p-q .
\end{aligned}
$$

Equivalently these are the only zero-sum eigenrows of each compression up to scale. The result survives any change of diagonal values preserving the same unequal singleton and equal pair. There is no nonzero row balanced for both operators since $\mathbf1,m\mathbf1,k\mathbf1$ span the triple.

There is a physical catch. $l_k k=0$ and even $KP^Tl_k^T=0$. A sensor measuring only spring force cannot recover $b$. It would need access to a displacement or a free wave. Also the selected triple is open. The omitted rows of $(I-P^TP)MP^T$ send $7q/81$ to each of 8 and 11 and $7r/81$ to each of 4 and 16. For $K$ they send $-r/9$ to each of 4 and 16. Repeated propagation cannot be computed by powering these compressions alone.

## 3. What symmetry can and cannot supply

The three lateral ports are equivalent under every permutation for $F$. On their zero-sum plane the rotation $R(p,q,r)=(r,p,q)$ has no fixed direction. If a third-turn leaves the two scalar chamber labels unchanged, an equivariant linear map $L$ must satisfy $LR=L$. Each row is constant, hence zero if it rejects common offsets. Even allowing chamber permutations gives the same conclusion because a cyclic group of order three has only the trivial action on two labels.

A second test concerns chamber exchange. In common and difference coordinates its matrix is $\operatorname{diag}(1,-1)$. For the proposed pair of rows

$$
L=\begin{pmatrix}0&-1&1\\1&-1&0\end{pmatrix},
\qquad LL^T=\begin{pmatrix}2&1\\1&2\end{pmatrix}.
$$

There is no orthogonal port action $X$ satisfying $LX=\operatorname{diag}(1,-1)L$. Taking row Gram matrices would change the sign of the off-diagonal entry. This rules out a direct identification of chamber exchange with a lateral mirror under these conventions. The squared singular values are 3 and 1, so equal overall scaling cannot turn this wiring into a lossless two-mode basis change. A passive attenuated readout is possible with an overall amplitude factor at most $1/\sqrt3$ and provision for the remaining power. The symmetry tests concern scalar labels and linear maps. Spatially structured chamber fields can carry other representations.

## 4. Test the missing assumptions independently

Assign $a$ to common amplitude and $b$ to difference amplitude with a relative real gain $g>0$ on $a$. Rotate the Chapter 5 triple $(0,1,1)$ through $(1,0,1)$ and $(1,1,0)$. The signed responses are

$$
13,\qquad 17+4\frac{g^2-1}{g^2+1},\qquad21,\qquad13.
$$

Equal magnitudes give the middle value 17. Reversing the roles at equal gain gives $21,17,13,21$. Both preserve the selected edges. Identical lead impedances do not determine the two sensor gains.

**Converse.** For any real linear detector rejecting common offsets, write its rows as $(x,y,-x-y)$ and $(z,w,-z-w)$. A first reading of 13 requires $x=0$. A third reading of 21 requires $z+w=0$. The middle reading of 17 requires $y^2=z^2\ne0$. Thus the two balanced rows with equal magnitudes are necessary as well as sufficient within this class. This converse uses the requested readings and serves as a check on the independent construction in Section 2.

**A discriminating experiment.** Drive 0, 7 and 14 separately in the same normalization and measure the common and difference amplitudes before the junction. The respective column pairs should be $(0,1),(-1,-1),(1,0)$ up to fixed row signs and a common scale. A uniform triple should give zero. Measuring a nonzero forbidden entry or unequal calibrated magnitudes rejects the proposed wiring even if a particular initial pulse looks periodic. The actual boundary conditions still need to select the taps, their chamber roles and relative gain.

## Reproduce

Use Python 3 with SymPy, assertions enabled. From this directory run

```sh
python geometry.py > geometry.txt
python verify.py > verify.txt
python modes.py > modes.txt
python signed.py > signed.txt
python check.py > check.txt
```

| Scope | Script | Results |
|---|---|---|
| Balanced rows, leakage, exchange and converse | [geometry.py](geometry.py) | [output](geometry.txt) |
| Three-port law, full tensor comparison and spectrum certificate | [verify.py](verify.py) | [output](verify.txt) |
| Common and difference invariance | [modes.py](modes.py) | [output](modes.txt) |
| Fixed signed detector | [signed.py](signed.py) | [output](signed.txt) |
| Surviving spaces and two-chamber ranks | [check.py](check.py) | [output](check.txt) |

All scripts import the same [64-address construction](../model.py). Decimal displays follow rational calculations.
