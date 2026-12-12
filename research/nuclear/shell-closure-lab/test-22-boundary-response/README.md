# Test 22 · A differential face read detects the interior

**Completed · Conditional linear response.** [Task](TASK.md) · [Verifier](verify_response.py) · [Exact moments and ranks](results.json) · [Numerical residues](poles.csv) · [PDF](poles.pdf)

## Question and method

Can a boundary read detect the 12 contacts at the common weight from [Test 21](../test-21-junction-strength/)? Use $L_1=L_0+M^TM$, with $L_0$ the exterior graph Laplacian. The face matrix has entry $1/\sqrt{27}$ when the word omits that face label, zero otherwise. Its Gram matrix has diagonal 1 and off-diagonal $8/27$. The extreme-cell read selects 000, 111, 222, 333 and has identity Gram matrix.

For each read $F$ expand $F^T(zI-L)^{-1}F$ at infinity. The coefficient of $z^{-j-1}$ is $F^TL^jF$. The verifier computes 128 exact moments before division by the column normalization squared. Cayley–Hamilton on the 128-dimensional direct sum makes this a sufficient equality check. Every moment matrix has constant diagonal and constant off-diagonal, so one scalar describes the common direction and another describes each of the three zero-sum directions.

## Results

| Read | Common direction | First changed moment for a unit contrast | Full minus exterior |
|---|---|---:|---:|
| Faces | identical | 1 | 8/27 |
| Extreme cells | identical | 13 | 8 |

For example, apply and read the four face coefficients $(1,-1,0,0)/\sqrt2$. The difference appears in the first Laplacian moment. The signal is normalized in drive space. Deleting the alternative matching of Test 21 first changes moments 3 and 11 respectively.

**Why 13 appears.** Let $r$ be the least nonnegative power for which $ML_0^r F$ is nonzero. In a word made of $L_0$ and $M^TM$ with at least one added term, the outermost added terms need at least $r$ powers on each side. The first difference therefore has order $2r+1$ and equals $(ML_0^r F)^T(ML_0^r F)$. Direct integer multiplication gives $r=0,6$ and before normalization both Gram matrices are $8I-2\mathbf1\mathbf1^T$. This explains the order 13 without invoking the coupling polynomial.

![Observable residues of the contrast reads](poles.png)

The exact rank of the projected columns $MQ L^j F$ for $0\le j<64$ is **one** on the full graph for either read and their union. Here $Q$ averages over the chosen threefold rotation. Those columns span only one of the four invariant interior directions. The other three are inaccessible under these drives. The residue table groups numerical eigenvalues within $10^{-8}$ and includes groups with zero weight. Poles are graph eigenvalues in dimensionless units.

## Physical limit

[Test 11](../test-11-three-faces/) uses 33 and 36 internal coordinates. The repository's [recursive assembly](https://github.com/fielddynamics/research/blob/main/research/isobar-contrast/verify_recursive_quartets.py) couples 64 copies of the 36-coordinate cell via port blocks. Its diagonal is the same native cell operator at each site. A common normalized one-vector compression per cell therefore gives a constant diagonal, whereas the scalar Laplacian has degree three at the four extreme sites and four elsewhere. Even allowing a common offset and scale leaves that mismatch. A port reduction can also depend on frequency. Neither the scalar map, a degree correction, nor an energy per edge follows from these equations. A rank-one response in this test does not constrain every other possible drive.

Run `python test-22-boundary-response/verify_response.py --plot` from the lab root.
