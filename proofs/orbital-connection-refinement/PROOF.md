# Refining orbital channels into affine-connection slots

GFD Proof 30 · Finite geometry and connection-slot algebra

The sixteen first-level Triforce channels form a complete angular readout through the \(f\) modes. Refining each channel into four children gives the sixty-four addresses used by the connection dictionary. We compute the induced symmetric and torsion projections, identify the precise torsion type reached by the balanced orbital modes, and determine which parts of the result depend on equal weights.

## 1. Labels and the connection dictionary

Let \(I=\{0,1,2,3\}\). A coarse amplitude \(x_{ij}\) is on face \(i\) and its child \(j\). The child with \(j=i\) is central. The finer address \((i,j,k)\) adds a grandchild, with central label \(k=i\). There are four first-level tiles per face and sixteen second-level tiles per face.

Write \(V=\mathbb C^4\) with orthonormal label vectors \(e_i\). The slot space is

$$
\mathcal C=(V\otimes\operatorname{Sym}^2 V)\oplus(V\otimes\Lambda^2 V).
$$

Here the Euclidean label metric identifies the two lower-index label spaces with \(V\). We use orthonormal symmetric and wedge bases. For example, \(e_a\wedge e_b\) denotes the unit vector \((e_a\otimes e_b-e_b\otimes e_a)/\sqrt2\) for distinct labels. Norm fractions below are squared norms in this convention.

Proof 23 gives a signed, orthogonal dictionary \(\Phi\) from the sixty-four fine addresses to the slots of \(\mathcal C\), equivariant under proper tetrahedral label permutations \(A_4\). Write \(S_{ab}\) for the unit symmetric lower-index vector indexed by the unordered pair \(a,b\), including \(a=b\). The dictionary is

| Fine address | Connection slot |
| --- | --- |
| \((i,j,j)\) | \(e_i\otimes S_{jj}\) |
| \((i,i,k)\), \(k\ne i\) | \(e_i\otimes(e_i\wedge e_k)\) |
| \((i,j,i)\), \(j\ne i\) | \(e_i\otimes(e_k\wedge e_l)\), with \((i,j,k,l)\) even |
| \((i,j,k)\), all distinct, with unused \(l\) | \(e_i\otimes S_{il}\) for even \((i,j,k,l)\), and \(e_i\otimes S_{jk}\) for odd \((i,j,k,l)\) |

The pointing sign \(Q_{ijk}=(-1)^{[i=j]+[i=k]}\) maps under \(\Phi\) to the symmetric/torsion grading. The basis maps and their symmetry hypotheses come from [Proof 23, Theorems 3–5](https://github.com/fielddynamics/research/blob/main/proofs/recursive-triforce-closure/README.md).

The four fixed diagonal pairs and the six two-element off-diagonal orbits of face-pair reversal give \(4+6\) swap-even and \(6\) swap-odd coarse directions. The fine pointing counts on a single face are also \(10/6\), obtained by counting the two refinement signs. The calculation below determines how these two counts are related by the lift.

## 2. Equal-weight refinement and its torsion fraction

Define \(Lx\) by \((Lx)_{ijk}=x_{ij}/2\), and set \(M=\Phi L\). The factor \(1/2\) makes \(L\) an isometry because every parent has four children. Write \(D\) for the projection onto the four coarse diagonal coordinates, and \(P_{\mathrm{tor}}\) for the torsion-slot projection. Then

$$
L^\dagger QL=\frac12 I-D,\qquad
M^\dagger P_{\mathrm{tor}}M=\frac14 I+\frac12 D.
$$

**Proof.** On each parent fiber, the compression of \(Q\) is the average of its four signs. Since \(\sum_k(-1)^{[i=k]}=2\), the average is \(-1/2\) for \(j=i\) and \(+1/2\) for \(j\ne i\). The torsion projection on fine addresses is \((I-Q)/2\), giving the second formula. In particular, every off-diagonal coarse amplitude yields \(3/4\) symmetric norm and \(1/4\) torsion norm.

The dictionary gives more detail on the off-diagonal fibers. For \(i\ne j\), the four \(k\) values land in four distinct slot classes:

| Child choice | Slot class | Squared-norm share |
| --- | --- | ---: |
| \(k=j\) | Symmetric, equal lower indices | \(1/4\) |
| \(k\notin\{i,j\}\), with even label order | Symmetric, distinct lower indices including the upper label | \(1/4\) |
| \(k\notin\{i,j\}\), with odd label order | Symmetric, distinct lower indices excluding the upper label | \(1/4\) |
| \(k=i\) | Torsion, lower indices excluding the upper label | \(1/4\) |

These are orthogonal slot classes. The four equal shares hold as quadratic forms on the entire off-diagonal coarse space, so they also hold for coherent superpositions.

Coarse face-pair reversal \(\tau x_{ij}=x_{ji}\) is a distinct operation. A lift that assigns each parent only to its own children cannot intertwine \(\tau\) with \(Q\). For an off-diagonal basis vector at \((i,j)\), applying \(Q\) after the lift keeps its support in the \((i,j)\) fiber. Lifting after reversal puts its support in the disjoint \((j,i)\) fiber.

## 3. The five angular modes give the balanced arrays

Use the four tetrahedral sign vectors \(n_i\), given by the cube vertices with sign product \(+1\). In face-first notation the native tile directions are \(p_{ii}=-n_i/\sqrt3\) and \(p_{ij}=(3n_j-n_i)/6\) for \(i\ne j\). These are the first-level directions from the [orbital face-pair calculation](../../research/electron-configurations/resonant-face-pairs/).

Consider the \(d\)-type samples of \(X^2-Y^2\) and \(3Z^2-1\) on the unit sphere, and the \(f\)-type samples of \(X(Y^2-Z^2)\) and its cyclic permutations. All five vanish at \(p_{ii}\). For \(i\ne j\), the signs of \(n_i,n_j\) agree in exactly one coordinate. On that coordinate \(p_{ij}\) has squared component \(1/9\); on the other two it has squared components \(4/9\).

The two \(d\) functions take the following values for agreement in the first, second, or third coordinate, respectively: \((-1/3,1/3)\), \((1/3,1/3)\), and \((0,-2/3)\). Every row and every column contains one of each matching. These two independent arrays therefore have zero row and column sums and are swap-even.

The three \(f\) values at a pair \((i,j)\) are exactly the components of \(-n_i\times n_j/9\), as follows by substituting the equal and opposite signs in the three coordinates. This gives swap-odd arrays with zero row and column sums because \(\sum_i n_i=0\). The cross products span three dimensions. The symmetric pair of \(d\) arrays and antisymmetric triplet of \(f\) arrays therefore span the five-dimensional space

$$
\mathcal B=\{x:\ x_{ii}=0,\ \sum_i x_{ij}=0,\ \sum_j x_{ij}=0\}.
$$

Its dimension also follows from the incidence constraints on the connected bipartite graph of twelve off-diagonal pairs and eight row and column vertices. These five angular profiles are the balanced, linearly dark modes in the native face-pair study.

## 4. Which kind of torsion the modes reach

In the Euclidean label convention define the contraction \(C(e_i\otimes(e_a\wedge e_b))=\delta_{ia}e_b-\delta_{ib}e_a\) and exterior product \(W(e_i\otimes(e_a\wedge e_b))=e_i\wedge e_a\wedge e_b\) on the torsion sector. Both vanish by definition on the symmetric sector. Their images on the input side are orthogonal and have rank four. Indeed, contraction uses only slots where the upper label occurs among the lower labels, while exterior product uses only slots with three distinct labels. Within each coordinate of either output there are exactly three orthonormal input slots with unit magnitude, so \(CC^\dagger=3I\) and \(WW^\dagger=3I\).

On the uniform lift their values are particularly simple. Number the four labels starting at zero, and orient \(e_{\widehat j}\) by taking the three labels excluding \(j\) in increasing order. Then

$$
(CMx)_j=\frac12\sum_{i\ne j} x_{ii},\qquad
(WMx)_{\widehat j}=\frac{(-1)^{j+1}}2\sum_{i\ne j}x_{ij}.
$$

**Proof.** Incident torsion comes only from \((i,i,j)\) and contracts to \(e_j\). The nonincident slot for \((i,j,i)\) wedges to the triple with missing label \(j\). Its coefficient has sign \((-1)^{j+1}\) for every \(i\ne j\) because the slot was oriented by requiring \((i,j,k,l)\) to be even. All fine coefficients are half their coarse value.

For \(x\in\mathcal B\), both expressions vanish. The torsion contribution is therefore in the joint kernel of contraction and exterior product, the sixteen-dimensional tensor part of this Euclidean torsion-slot decomposition. It is supported on the nonincident slots. In particular, a mode can have positive torsion-slot norm while both its trace and axial parts vanish.

More generally, \(CMx=0\) requires zero diagonal because its restriction to the four diagonal labels is \((J_4-I_4)/2\), an invertible map. Once the diagonal is zero, \(WMx=0\) requires the four column sums to vanish. This gives an eight-dimensional preimage of the joint kernel under uniform refinement. The five balanced orbital modes lie within that preimage.

## 5. Changing the refinement weights

A parent-local lift sends each coarse coordinate only to its own four children. If it is \(A_4\)-equivariant, its weights take the following form.

- For a diagonal parent there is one coefficient for the central child and one common coefficient for the three lateral children. The parent's threefold stabilizer permutes the latter cyclically.
- For an off-diagonal parent there are four coefficients: for \(k=i\), for \(k=j\), and for the remaining \(k\)'s distinguished by the parity of \((i,j,k,l)\). Proper rotations act freely and transitively on the twelve off-diagonal parents, so these four coefficients are shared across them.

These account for all possibilities by the orbit and stabilizer descriptions. Normalize the squared moduli on each parent fiber to sum to one. Write \(\gamma\) for the coefficient of \(k=i\) on an off-diagonal parent. For any \(x\in\mathcal B\), its torsion fraction is now \(|\gamma|^2\). This value can range from zero to one. Regardless of that choice, the torsion is nonincident and its exterior-product coefficients are the same signed column sums multiplied by \(\gamma\), so contraction and exterior product still vanish. Thus both orbital sectors have the **same total torsion fraction for every lift in this class**. The \(1/4\) value is specific to equal weights.

The hypotheses matter. A parent-specific central coefficient can weight the column sum unevenly and produce an axial signal. Replacing the Euclidean first-label identification by one with a negative sign on one label can also produce an axial signal, because the column sum then weights one of its rows with the opposite sign. These are statements about the chosen slot dictionaries and traces. A physical Lorentzian connection and the refinement weights selected by its dynamics require additional input.

## Verification

The accompanying Python verifier checks the complete slot dictionary, the permutation actions, the native sample formulas, the exact norm operators and the trace and exterior maps. It tests symbolic complex refinement weights, the zero- and full-torsion endpoints, and explicit symmetry and metric counterexamples. A separate check expands the slot coordinates into full three-index tensors, then uses direct transposition, contraction and antisymmetrization on all sixteen coarse basis vectors and 512 fixed-seed complex superpositions.
