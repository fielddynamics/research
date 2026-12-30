# A second Pascal shell in the changes of lines

Take the alternating 24-address pattern in B on site 0. Actively change the same subset of its six lines at every address. **Exactly 24 of the 64 change masks open a scalar response. They are precisely the signed Yang Hui shell again.** Each individual line change stays dark in that read. For instance changing lines 3 and 5 together opens the response.

This is a preparation test. Reordering both the field and its operators as a passive coordinate change would leave every measurement unchanged. The calculation establishes a relation in the [six-line model](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/tetb-coordinates/README.md) and makes no historical claim.

## Exact mask law

Use the bottom-to-top bits of the lower and upper trigrams in that order, with line weights 32, 16, 8, 4, 2, 1. Pair the corresponding bits into three digits $(c,u,k)$ and put $f=c\oplus u\oplus k$. The tile index is $16f+4c+u$. Define $\chi(i)$ by the alternating sign of $(c,u,k,f)$, zero for repetitions. Equivalently its support is the one-hit reflected Yang Hui set with multinomial 105. For mask $m$ the normalized launch is

$$ z_m(i)=\chi(i\oplus m)/\sqrt{24}. $$

Let $v$ have a tetrahedrally invariant B read on site 0. Denote its amplitudes by $v_0,\ldots,v_4$ according as all three indices $f,c,u$ coincide, just $f=c$, just $f=u$, just $c=u$, or all are distinct. Then

$$
v^\dagger z_m = \frac{4}{\sqrt{24}}
\overline{(v_0-v_1-v_2-v_3+2v_4)}\,\chi(m).
$$

Every permutation of the four labels is affine over the two-bit field. Under simultaneous relabeling by $p(x)=Lx+b$, the XOR difference between word and mask transforms by $L$. Translation is even, so the launch transforms with the sign of $p$. Each class sum thus alternates as a function of the mask. If the mask has a repeated digit a transposition of two unused labels fixes it and forces zero. On the distinct masks evaluate just one representative, mask 10 (001010, word 012). Its five unnormalized class sums are $(4,-4,-4,-4,8)$. This proves the coefficient and the entire law.

The same symmetry argument works for any equivariant evolution followed by an invariant linear read, even with the optional regular contact force, by uniqueness and global sign symmetry. The time-dependent coefficient can vanish. This argument applies at zero crystal momentum or in isolation. A fixed individual port breaks the full permutation symmetry.

## A direct scalar origin signal

All masks have zero initial [visible parent power](REGISTRATION.md) since each change permutes the four children within a relabeled parent. Every mask has energy 3 per unit power in the linear cell by integer multiplication. For an isolated source and the two [periodic port laws](GRAVITY_POLE.md), the initial source scalar amplitude and its first derivative vanish. Exact multiplication gives

$$ (H^2 z_m)_{128}=\frac{8}{\sqrt{24}}\chi(m). $$

Thus the source scalar origin amplitude starts at $-4t^2\chi(m)/\sqrt{24}$ and its power starts at $2t^4/3$ on every active mask. In the periodic pair the second site's coefficient in $H^2 z_m$ is smaller by a factor of nine for resolved coupling and vanishes at that order for uniform coupling. This result uses no forcing. The overlap with the normalized lowest periodic mode of positive source scalar component has coefficient 0.0389934402 for resolved coupling and 0.0403493003 for uniform. These different scalar measurements agree on the selected masks. Nonzero mode overlap alone establishes neither a static source nor a gravitational charge.

**Do ordinary hops apply the same gate?** Within an isolated cell every direct tile-to-tile hop has a dark XOR mask, including hops across chambers. In the B-to-B block of $H^2$, 12 active masks occur on at least one pair. All 24 occur in $H^3$. At zero momentum across the two sites, 48 of 196 resolved links and 384 of 832 uniform links carry an active mask. Only six distinct active masks occur there, numbered 10, 11, 17, 19, 25 and 26. A collection of weighted links does not implement a uniform change on every address. The original signed preparation remains scalar-dark under the [actual evolution](RECTIFY.md).

## Other active transformations

Push the signed B amplitudes to the transformed addresses. Sum colliding amplitudes coherently and renormalize. “Hops” counts mapped inputs with a nonzero off-diagonal B surface link to their output, out of 64 inputs. The overlap column uses the positive-origin convention above.

| Transformation | Hops | Visible parent share | Resolved lowest-mode overlap |
|---|---:|---:|---:|
| Flip line 1, 2, 4 or 5 individually | 0 | 0 | 0 |
| Flip line 3 or 6 individually | 16 | 0 | 0 |
| Complement all lines | 0 | 0 | 0 |
| Reverse six lines | 0 | 0 | 0 |
| Exchange trigrams | 8 | 0 | 0 |
| Nuclear trigrams | 2 | 1/4 | −0.030353678 |
| Binary successor | 16 | 1/6 | −0.003582509 |
| King Wen successor | 2 | 7/48 | −0.001791254 |

Complement and reversal preserve the sign pattern. Exchanging trigrams flips the whole sign. Nuclear trigrams read lines 2,3,4 below and 3,4,5 above, leaving only 16 outputs. Squared norm falls from 24 to 16 before normalization. This compression would require extra assumptions as a physical operation. Both orderings use cyclic succession, including the final-to-initial link. The verifier lists the traditional King Wen order explicitly as lower and upper trigram pairs and checks its reversal/complement pair rule. Neither successor permutation equals a Hamiltonian step. The comparison measures only the chosen launch and read.

Run **python -B line_gate.py**. The script verifies the exact class sums and second derivatives on all masks, counts the links from both interface matrices and checks the overlaps against the live JavaScript engine.
