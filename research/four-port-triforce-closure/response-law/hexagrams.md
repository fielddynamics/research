# Exploratory comparison with the I Ching coordinates

This calculation uses the [TetB atlas](../../exploratory/i-ching/tetb-coordinates/) as a coordinate system. It tests a correspondence between finite sets and linear operators. It supplies no historical or experimental evidence for a gravitational law.

## Where the 24 addresses lie

Read the lower and upper trigrams as numbers $a,b$ with weights 4, 2, 1 from bottom to top. Yin is zero and yang is one. Pair positions $(1,4),(2,5),(3,6)$ and write the three digits as $d_i=2a_i+b_i$. The atlas transformation $(a,b)\mapsto(b,a\oplus b)$ cycles digits $1\to3\to2\to1$, fixing zero. In the chapter's field encoding this is multiplication by $\omega^2$. It generates the same triples as multiplication by $\omega$.

The atlas shared zone is the union where at least one of $a,b,a\oplus b$ is 0 or 7. This is equivalent to at least two equal digits, since any pair of binary two-bit points lies on a line of constant first bit, second bit or XOR. Let $u$ denote its indicator and $m$ the Chapter 5 difference indicator. For address $(i,j,k)$ the atlas radius satisfies

$$
 64r^2=35+64[i=j]+32[i=k]+16[j=k].
$$

| Scaled squared radius | Digits | Count | Shared | Difference |
|---:|---|---:|:---:|:---:|
| 35 | All distinct | 24 | No | No |
| 51 | Only last two equal | 12 | Yes | No |
| 67 | Only first and last equal | 12 | Yes | Yes |
| 99 | Only first two equal | 12 | Yes | Yes |
| 147 | All equal | 4 | Yes | No |

The 24 difference addresses lie entirely in the 40-cell shared zone. They are disjoint from the 24 inner addresses. The remaining 16 shared addresses form one whole plane, $j=k$, including the four core cells.

## A one-station difference

In the chapter's Singer numbering $h_{15}=4[j=k]-1$. Thus $u-m=[j=k]$ and

$$
\begin{aligned}
8m&=3\mathbf1+h_7+h_{14}-h_9-h_{15}-h_{18},\\
8u&=5\mathbf1+h_7+h_{14}-h_9+h_{15}-h_{18}.
\end{aligned}
$$

After subtracting their respective uniform means the masks differ only in the sign of station 15. Their squared norms are both 15 and their inner product is 9, giving correlation $3/5$. The two centered indicators therefore generate cyclic bases by the [signed-line theorem](../torsion-line/) and complementation. Station 15 is in the finest grade. This sign change is distinct from reversing all four middle modes.

## Three ways to obtain the same traces

Compare the depth involution with the atlas's inner-only trigram exchange and buried contact. Each atlas operation fixes the shared zone pointwise in this comparison. For an inner word, exchange swaps the two bits in each digit. Contact replaces the final digit by the unique missing corner. The atlas sometimes removes a different common line. Here all three operators act on the same uniform-mean-free 21-dimensional invariant space.

Each involution has four negative directions, hence trace 13 and a rank-17 even projector. The even spaces for contact and exchange intersect in dimension 16. Each intersects the depth-even space in dimension 13. One decisive input is $h_{14}=4[i=j]-1$. Both inner operations preserve it since all inner words have distinct digits. The depth involution reverses it since it belongs to the middle grade. The same counts lead to different physical predictions.

[Exact enumeration](hexagrams.py) · [Output](hexagram-checks.txt)
