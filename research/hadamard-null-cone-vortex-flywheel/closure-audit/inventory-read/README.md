# What TetA can infer about TetB during closure

[Verifier](verify_read.py) · [Native model](../stage_vii.py) · [Time-face resonance](../time-face-resonance/REPORT.md) · [Proof 26, §§2–4](../../../../proofs/recursive-field-closure-response/PROOF_26.md)

## Question and answer

Does one chamber need to receive a list of occupied addresses to respond to the other? Proof 26 requires access to whatever changes the selected settlement. Here we ask a narrower, answerable question. How much of the other chamber's **instantaneous field** can the inherited Stage VII interaction distinguish?

The scalar overlap sets the strength of the read. The pattern of the response carries more information. With full complex amplitudes and their derivatives at TetA, a known shared centre and a known model, one can recover TetB up to one overall sign when the coupling is open. In particular its squared norm is recoverable. No map from the nuclear inventory to those amplitudes is assumed. This is an inverse problem on a finite dynamical model, not evidence of physical transmission between nuclei.

## 1. What is read

Write $a,b\in\mathbb C^{16}$ for TetA and TetB. Each has twelve directed outer amplitudes and four inner amplitudes. The 33rd coordinate is the shared centre. Use $C=V_{AB}$ for the full cross block (the model also uses a smaller three-mode matrix named C). With $t>0$ the gain parameter, $\chi_0=59/308$, and $\psi$ the full state, the native equations give

$$
u=\operatorname{Re}(a^\dagger Cb),\quad g(u)=\frac{(1+t)u}{t\chi_0+|u|},\quad
r=i\dot a-(H_0\psi)_A=g(u)Cb.
$$

The subtracted term uses only $a$ and the shared centre. The contribution of this cross block to $d\|a\|^2/ds$ is $2g(u)\operatorname{Im}(a^\dagger Cb)$. That current can vanish while $r$ is nonzero. The shared centre can also contribute to the total derivative.

A concrete counterexample uses $a=e_{01}$ and either $b=e_{10}$ or $b'=e_{10}+e_{20}-e_{30}$. Both have overlap $-1/2$, zero cross current and identical four inner responses. Their squared norms are **1 and 3**. The outer responses distinguish them. Thus even occupation cannot generally be inferred from those few readings alone.

## 2. Exact local accounting and inverse

Write $d=Cb$. Indices run from 0 to 3 and $i\ne j$ on outer coordinates. Directly from the inherited bonds,

$$
d_{ij}=-b_{ji}/2-b_j,\qquad
d_i=-\sum_{j\ne i}(b_{ji}+b_j).
$$

Combining one inner response with its three outgoing responses cancels the outer amplitudes. Define $s_i=d_i-2\sum_{j\ne i}d_{ij}$. Then

$$
s_i=\sum_{j\ne i} b_j,\qquad
b_i=\frac13\sum_k s_k-s_i,\qquad b_{ji}=-2(d_{ij}+b_j).
$$

Each of the four sums contains the other three inner amplitudes. The factor $1/3$ follows because each is counted three times. These are coherent sums, so signed or complex contributions can cancel. The explicit inverse checks exactly and $\det C=-3/4096$.

The gain can also be recovered in magnitude. Put $w=\operatorname{Re}(a^\dagger r)=g(u)u$. If $w>0$, the unique positive solution for $v=|u|$ is

$$
v=\frac{w+\sqrt{w^2+4(1+t)t\chi_0w}}{2(1+t)},\qquad
\frac{C^{-1}r}{g(v)}=\operatorname{sgn}(u)b.
$$

Thus the instantaneous read determines all relative phases among nonzero components and $\|b\|^2$. Replacing $b$ by $-b$ reverses the sign of the gain and leaves $r$ unchanged. This ambiguity concerns one instant. Near $u=0$ the inversion is poorly conditioned. At $u=0$ it fails outright. For $a=e_{01}$ any $b=i k e_{10}$ with real $k$ gives $r=0$, including $k=0$.

## 3. What survives frequency selection

Let $\Pi_\lambda$ be the spectral projectors of the full uncoupled $H_0$, including the centre. As a diagnostic freeze the scalar gain and average the linear interaction in the interaction picture. Unequal-frequency terms average away. This differs from averaging the nonlinear dynamics, where beat products can survive.

$$
Y=\sum_\lambda\Pi_\lambda V\Pi_\lambda,\qquad C_{\rm res}=Y_{AB}.
$$

For an exact calculation take the square-free characteristic polynomial $p$ of $H_0$ (six distinct frequencies) and set $q(z)=\mathrm{Res}_x(p(x),p(x+z))/z^6$. Its roots are the nonzero frequency differences. The commutator operator $\mathcal L(X)=H_0X-XH_0$ has those differences and zero as eigenvalues. Hence $Y=q(\mathcal L)V/q(0)$. The verifier uses rational entries throughout this calculation, then checks it independently with numerical eigenspaces.

| Linear response inspected | Complex rank |
|---|---:|
| Full cross block | 16 |
| All equal-frequency blocks combined, TetB to TetA | 16 |
| Four inner rows of either block | 4 |
| Equal-frequency response on the frequency-1 band | 8 |
| Four inner rows on that resonant band | 0 |

At frequency 1 the three outgoing outer amplitudes at each of four sites sum to zero, leaving two free per site. The inner amplitudes vanish. The full resonant cross block transmits these patterns, but the four inner rows miss all of them. The frequency-filtered operator also has local terms. The nonlinear inverse in §2 applies to the original interaction and is not inferred from this rank calculation.

## 4. What remains to prove

Proof 26 gives a count in the constant Walsh coefficient and imbalance in the contrasts. A completed block can lose every finer contrast while retaining its count. The native chamber equation operates on complex amplitudes. It contains no rule assigning a 64-address occupancy vector to those amplitudes, or specifying which parts of $r$ determine final settlement.

A decisive follow-up would derive that encoding from the native dynamics and test whether two inventories that require different settlements ever produce the same accessible read. Include a filled block and an empty one, a phase reversal, and equal counts with distinct arrangements. A silent contrast by itself cannot certify closure.

Run **python -B verify_read.py** with NumPy, SciPy and SymPy. This checks the exact matrices, the frequency filter, 300 seeded native derivative inversions at three gain settings, the sign ambiguity and the counterexamples. There is no fitted energy or frequency scale.
