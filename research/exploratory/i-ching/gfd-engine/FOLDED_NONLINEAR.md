# How a hidden folded cube becomes visible

For a single cell with the [optional native vacancy force](CONTACT.md), any positive $g$ leaves just **one complex line** of the [four-mode cube](FOLDED.md) invariant. Every other initial state of that cube has positive power outside it at order $t^2$. The power visible to the parent starts much later, at order $t^6$. This distinction holds even for the equal-magnitude Walsh characters.

Assume default hopping, zero depth term, and all radii below capacity. The initial state is $z(0)=Gv$. Here $v$ is in the integral coordinates of [folded.py](folded.py), so a unit state obeys $48\|Pv\|^2+64\|Qv\|^2=1$ with $P=\mathbf1\mathbf1^\top/4$ and $Q=I-P$. Write $R$ for the parent read, which takes the sum divided by two on each child quartet and retains the origin. The orthogonal projector onto the folded cube is $\Pi=FF^\top$.

## What moves first

Recall $G=2C+B$. The signed rows in both chambers have values $2\chi v_c$ with channel $c$. Their contact partner exchanges the omitted face and remaining digit, keeping $c$ and reversing the sign. The base pattern $Bv$ vanishes at every contact. Thus for each channel

$$
r_c=2|v_c|,\qquad w_c=\frac{g r_c}{1-r_c}v_c,\qquad N(Gv)=2Cw.
$$

Using $HG=GK$, the part of the velocity outside the cube is $-2i(I-\Pi)Cw$. Direct substitution of $C^\top C=12I$, $G^\top C=24I$ and $G^\top G=48P+64Q$ gives

$$
\|(I-\Pi)z(t)\|^2=12\|Qw\|^2t^2+o(t^2).
$$

For $g>0$, the map from each $v_c$ to $w_c$ preserves phase and has strictly increasing output magnitude for $0\le |v_c|<1/2$. Hence $Qw=0$ if and only if all $v_c$ agree. On that uniform line the state evolves exactly as $z(t)=e^{-i(1+g r/(1-r))t}Gv$ with $r=2|v_c|$. This includes the zero state. Every nonuniform launch immediately departs. The invariant line is the equal-chamber Pascal sign.

## The first parent signal

For a parent $(f,c)$ with $f\ne c$, write $u,k$ for the other two labels in either order. Define $\chi=\varepsilon_{cukf}$, $d=w_k-w_u$ and

$$
T_c(d)=d+\frac{g v_c}{r_c(1-r_c)^2}\operatorname{Re}(\bar v_c d).
$$

Use $T_c(d)=d$ when $r_c=0$. Then, on either chamber,

$$
(Rz(t))_{fc}=-\frac{2i}{3}\chi T_c(d)t^3+o(t^3).
$$

Base parents and origin have zero coefficient through this order. The result is independent of how $u,k$ are ordered. They reverse the signs of both $\chi$ and $d$.

**Derivation.** Use $X$ for the sign grouped by missing face. The integer identities $HC=2B+3C-2X$, $RC=RHC=RG=0$ and $(RH^2Cw)_{fc}=-2\chi d$ follow from the shared edges. Since $z'(0)=-i(GKv+2Cw)$, its values on signed rows are channel dependent times $\chi$. To first order the radii stay channel dependent and the force stays in the image of $C$. Thus the second-order Taylor expansion of $z$ contains $-HCw\,t^2$ plus terms in the images of $G,C$. This gives $(RHz(t))_{fc}=2\chi d\,t^2+o(t^2)$.

The signed rows now have the form $\chi(2v_c+a_ct+b_ct^2+2w_ft^2)+o(t^2)$. A pair at fixed $c,u$ has faces $f,k$. Its radius acquires a face-dependent term $2\operatorname{Re}(\bar v_c(w_f+w_k))t^2/r_c$. For the two signed children of a fixed parent, the common $w_f$ cancels and the other term differs by $d$. Differentiating $gr/(1-r)$ and applying the quartet read gives the remaining term $2\chi(T_c(d)-d)t^2$ in $RN(z(t))$. At a zero initial radius, the signed pair is $O(t)$ and its face-dependent perturbation is $O(t^2)$, so the force difference is $O(t^3)$. Integrating $i(Rz)'=RHz+RN$ proves the formula.

The real-linear map $T_c$ expands or preserves every length. It adds a positive semidefinite radial term. Since $(RH^2C)^\top RH^2C=64Q$, the parent power coefficient obeys

$$
\lim_{t\to0}\frac{\|Rz(t)\|^2}{t^6}\ge\frac{64}{9}\|Qw\|^2.
$$

In particular no nonuniform member of this cube can remain hidden under the positive vacancy law. The argument concerns launches inside this sector. It does not classify all nonlinear hidden trajectories.

## Engine experiments

Run `python -B folded_nonlinear.py` from the engine directory. Every launch has unit total power. The rows below use $g=1$ and specify $v$ up to a positive normalization. Write $\zeta=e^{2\pi i/3}$.

| Direction of $v$ | Outside coefficient at $t^2$ | Parent coefficient at $t^6$ | Outside power at $t=1$ | Parent power at $t=1$ |
|---|---:|---:|---:|---:|
| $(1,1,1,1)$ | 0 | 0 | 0 | 0 |
| $(1,0,0,0)$ | 0.018173 | 0.010769 | 0.002763 | 0.0002524 |
| $(1,1,-1,-1)$ | 0.003827 | 0.002456 | 0.001449 | 0.0001022 |
| $(0,1,\zeta,\bar\zeta)$ | 0.005335 | 0.003182 | 0.002038 | 0.0001537 |

The audit checks the integer identities and compares the JS engine at twelve times through $t=2$ with an independent SciPy DOP853 integration of all 132 complex amplitudes. It adds an asymmetric complex launch at $g=1.5$ and a linear control at $g=0$. Maximum full-state error across these six tests was below $5\times10^{-13}$. Extrapolating the complex amplitude vectors from $t=0.001,0.002,0.004$ checked each nonzero leading coefficient to relative error below $5\times10^{-6}$. This is an isolated-cell result for the engine contact hypothesis, in dimensionless units.
