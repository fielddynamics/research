# How the middle four acquire their sign

Use the 21 zero-mean third-turn invariant contrasts and the notation of [the receiver analysis](../03-receivers.md). Let $P_1$ average the last two digits at fixed face. Let $P_2$ average only the last digit at fixed face and channel. They are orthogonal projections with nested ranges. On this space

$$
 P_1P_2=P_2P_1=P_1,\quad
 D_1=P_1,\quad D_2=P_2-P_1,\quad D_3=I-P_2.
$$

Their ranks are $1,4,16$ for the three $D$ projections. The uniform coordinate has already been removed.

## Two lossless reflections

For $j=1,2$ take $R_j=2P_j-I$. Each is self-adjoint and squares to the identity. Its action on any block is twice the block average minus the incoming value. For four amplitudes this reflection has diagonal entries $-1/2$ and off-diagonal entries $1/2$, a normalized Hadamard matrix. The first reflection acts on blocks of 16 and the second on blocks of four. A circuit that realizes both must preserve phase between stages.

$$
 U=R_1R_2=4P_1P_2-2P_1-2P_2+I
 =I-2D_2=D_1-D_2+D_3.
$$

| Grade | Rank | First sign | Second sign | Net sign |
|---|---:|---:|---:|---:|
| Face | 1 | + | + | + |
| Channel | 4 | − | + | − |
| Subchannel | 16 | − | − | + |

The reflections commute. Splitting an input equally between identity and $U$, then recombining the two arms coherently, gives outputs $E=(I+U)/2=D_1+D_3$ and $(I-U)/2=D_2$. Their squared norms sum to the original squared norm. The [junction model](response.md) gives $S(0^+)=U$ and $R(0^+)=E$ through a different calculation with the same choice of middle variables. This identifies the limiting operators, without requiring the finite-frequency junction to perform two successive reflections.

## Which ratio survives?

The signed traces are $\operatorname{tr} E=17$ and $\operatorname{tr}U=17-4=13$. The phase-sensitive slope ratio is $17/13$. For unit-power inputs summed over a full orthonormal basis the ratio is instead

$$
 \frac{\operatorname{tr}(E^*E)}{\operatorname{tr}(U^*U)}=\frac{17}{21}.
$$

Write $C$ for the Chapter 6 switch and $M=F^{\otimes3}|_V$ for the reflected amplitude map. Since $FP=PF=P$ for the one-digit averaging matrix $P$, $M$ commutes with both prefix projectors and hence with $U$. The switch generally commutes with neither $M$ nor $U$. Test a step $A=CUM$ in that order, with the rightmost operator acting first.

For an ideal matched receiver replace $M$ by $J=\operatorname{diag}(M_{ii})$ in the unit station basis. Every full circuit then visits four negative entries, so $A^{21}=pI$ for $p=\prod_i J_{ii}$. For $p\ne1$ the Green function is

$$
 \mathcal G=(I-A)^{-1}=\frac{\sum_{k=0}^{20} A^k}{1-p}.
$$

Only the zero-step term contributes to its diagonal. The common factor cancels in $\operatorname{tr}(E\mathcal G)/\operatorname{tr}(U\mathcal G)=17/13$. The same conclusion holds with arbitrary diagonal gains under the same routing and pole exclusion.

For the full mixing step $CUM$, the 21st power fails the scalar identity. Direct rational inversion gives the weighted trace ratio

$$
 \frac{295211162288291949094047593322282731772145277}
 {226926833649322664098937643754288521923365415}
 \simeq 1.3009090090443.
$$

This difference is measurable in the model. Selection of a matched output, coupling only through the middle averages and identification of this read with gravitational strength remain distinct hypotheses. See [the test script](response.py) and [the signed Green-function comparison](../04-closure.md).
