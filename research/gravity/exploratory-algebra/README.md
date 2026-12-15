# What the nine orbits tell us about the 28 channels

The supplied [50-test script](exploratory_algebra_50_tests.py) is preserved byte for byte. It reported [50 passes](original-output.txt). Eleven entries contain a literal True, six compare identical expressions, and the last counts entries. Several others check arithmetic rather than the proposed mechanism. The [separate audit](audit.py) evaluates 50 claims, with the interpretations below. [Audit table](audit.csv) · [Results](audit-output.txt) · [Seven further tests](tests.txt)

## The seven groups and their four members

Let $t$ implement $L$ and write $x=t^i$. The 63 vectors have two indices, $i\bmod7$ and $i\bmod9$. These are independent by the Chinese remainder theorem.

* $L^9$ leaves the second index unchanged and advances the first by two modulo seven. It therefore visits all seven groups. There are nine such orbits.
* Frobenius $x\mapsto x^8$ keeps the first index and negates the second. In each group it fixes the entry zero and pairs the other entries into $\{\pm1\},\{\pm2\},\{\pm3\},\{\pm4\}$ modulo nine.

This gives an exact seven-by-four array of **unordered pairs** with no choice of four orbits. Picking four whole vector orbits would give 126 possible sets of 28 vectors, each meeting every group four times. The quotient construction explains why these two counts describe different experiments.

The weight in the supplied code counts nonzero **quaternary coordinates**. The nine sums in exponent order are $18,16,14$ repeated three times. Multiplying by the scalar $t^{21}$ preserves that weight and sends the orbit index to $i+3\bmod9$. The three sums depend on the coordinate basis. They do not supply a derivation of the signed traces 13, 17 and 21.

## A direct test of the explanation

If the only operation is $L^9$, averaging over its seven steps makes the group totals equal. A source supported on a single column still costs $1/7$ after that average. To reach $1/28$ one also needs balance **within** the groups.

Include field squaring. On the four column labels it fixes $\{\pm3\}$ and permutes the other three in a cycle. In each row the special pair projects onto one direction of Proof 35. The other pairs cross between directions. Write $Q$ for uniform averaging over these orbits of sizes 7 and 21. For a unit nonnegative load whose special column has total share $x$, its cost after this averaging is

$$D=\frac{x^2}{7}+\frac{(1-x)^2}{21}
=\frac1{28}+\frac{(4x-1)^2}{84}.$$

The supplied Hamming weight gives a useful example. Weight each pair by the sum of its endpoint weights. The 56 nonfixed vectors have weight $144-18=126$. The special column carries $36/126=2/7$. This yields $D=37/1029$ after averaging, an excess of $1/4116$.

## A binary shear can remove the imbalance

Use the [skew Walsh labels](../frobenius-scale/) $(d,k)$ with binary dot product one. Each single-bit Hadamard conjugation exchanges corresponding bits of $d$ and $k$ up to an irrelevant sign. Even including all these exchanges, $L^9$ and field squaring leave the 7 and 21 separate.

Now apply a binary shear $M$ that replaces bit $b$ by $b\oplus a$. Its two-bit matrix over the binary field is the lower triangular Pascal block with rows $(1,0),(1,1)$. This is the first Sierpiński block, acting here on **address bits**. On the eight basis states it is a controlled-NOT permutation. Conjugation sends $(d,k)$ to $(Md,M^{-T}k)$. The resulting permutation $U$ of the 28 labels connects all channels together with $L^9$. All six choices of ordered bits pass.

Exactly one of the seven special labels stays special and six cross each way. Hence for a class-averaged load the special share becomes $x'=(2-x)/7$. With $P=\mathbf1\mathbf1^\top/28$ and $T=QUQ$ the exact identities are

$$T-P=-\frac17(Q-P),\qquad D(Tw)-1/28=\frac{D(Qw)-1/28}{49}.$$

One can even combine one unchanged average and seven switched averages to give $(Q+7T)/8=P$. This ratio is the algebraic cancellation weight. It does not establish a physical eight-step schedule. These are averages of intensities. A permutation by itself preserves the cost. The shear changes the cube bond adjacency, so it is an extra operation in this model. Its occurrence in the field dynamics remains open.

[Code](orbit_read.py) · [Exact output](orbit-output.txt)

## Audit conventions and reproduction

The audit interprets test 29 as $\mu(x)+\mu(1/x)=1$ for $x>0$ and test 30 as the drained AQUAL primitive with its additive constant set by integrating from zero. Test 31 concerns the four quotient orbits. Test 34 enumerates all 126 selections. Test 38 uses vector grades $3,12,48$ before division by three. Test 42 supplies explicit bounds. Test 50 replaces the count guard with the averaging identity and the Hadamard obstruction. The arithmetic checks of the inverse coupling are identities of the proposed expression only. Results for the response masks use the conditional quadratic model in [the previous study](../frobenius-scale/).

Run these commands in this directory, retaining the adjacent gravity studies.

    python -B exploratory_algebra_50_tests.py
    python -B audit.py
    python -B orbit_read.py
    python -B -m unittest -v
