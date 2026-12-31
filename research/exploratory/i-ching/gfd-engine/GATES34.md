# Where the gate decomposition meets the TIME vortex

This is the algebraic starting point for [Study 34](SECTORS34.md). It uses the paired trigram convention of the GFD research note ICHING_FINITE_FIELD_RECIPROCITY.md, the Chinese Pascal address tests in [Study 32](WALK32.md) and the six-site engine of [Study 31](CORE31.md). The statements about the chosen masks apply to these coordinates.

## From the 64 addresses to the TIME triangle

Use the paired-line coordinates x = (c,u,k), not the storage ordering (f,c,u). The face is f = c + u + k in characteristic two. Write the field element a + ωb as a + 2b in the arithmetic code. The engine stores the binary pair as 2a + b, so the check swaps 1 and 2. This change of basis matters when naming individual gates.

The centered gate column is Vq = 4·1[q·x=0] − 1, of squared length 192. For binary normals q, an equivalent test is q·a = q·b = 0 over the binary field. Both trigrams belong to the Fano line perpendicular to q. An ordered independent pair on this line goes around a triangle under R, and exchange reverses it. The seven lines account for the seven exchange-odd amplitudes in the R-fixed register.

| Normal | Test | Nonzero members of line |
|---|---|---|
| 100 | c=0 | 1,2,3 |
| 010 | u=0 | 1,4,5 |
| 001 | k=0 | 2,4,6 |
| 111 | f=0 (TIME) | 3,5,6 |
| 011 | u=k | 3,4,7 |
| 101 | c=k | 2,5,7 |
| 110 | c=u | 1,6,7 |

The four odd normals identify exactly the lines avoiding Heaven 111. Two distinct binary points span a unique line. Deleting Heaven and the three remaining antipodal pairs leaves the twelve octahedral bonds. Each belongs to one of these four triangles. Thus restricting the exchange-odd functions to the 24 signed records has rank four. The full octahedral cycle space has dimension seven. These two sevens have different meanings. The four gate columns are themselves exchange-even. They identify the supports of the loops, and exchange-odd amplitudes encode orientation.

For TIME, R carries (3,5) to (5,6) to (6,3), or A012 → A031 → A023. The first bond is the one reached at step 41 in Study 32. This follows from the octal schedule already used in the engine. No digit enters the equations of motion.

There is also an exact dual identity. With the sign convention of reference/gfd64/model.py the entire signed Pascal shell is χ = (V_(ω,ω²,1) − V_(ω²,ω,1))/4. This is one antisymmetric conjugate pair in the non-Fano sector. It is orthogonal to every binary gate. The locator and the signed excitation play different roles.

## The discarded phase channels

Over the complex numbers the full register splits into R eigenvalues 1, ζ, ζ² of dimensions 22, 21, 21, where ζ = exp(2πi/3). The supplied gate construction occupies the mean-zero part of the first sector. The other two sectors each carry one phase-sensitive coefficient per projective point.

In the single-cell corner model, simultaneous rotation of the nonzero labels cycles the three positive and three negative axial sites separately. The Hamiltonian commutes with this rotation and the contact pairs are permuted. Both the full and TIME-only masks preserve the rotation. By uniqueness, an invariant initial state remains invariant, so q+X=q+Y=q+Z and q−X=q−Y=q−Z. Every triangle has two equal amplitudes and a zero-current edge. All intergroup currents are equal in the same orientation, hence are a gradient. The cycle part vanishes. Also, the extra corner drive QJ kills the entire invariant surface sector. This assumes compatible symmetry in both chambers and the core. A single gate embedded in a nonsymmetric environment need not obey this restriction.

For a pure nontrivial R character the three amplitudes on an axial triple are proportional to (1,ζ,ζ²) in one order or the other. The contact force respects common phase, so this property persists. Where the triple is occupied the currents circulate with equal magnitudes √3 |q|²/2 and fixed direction. This proves why the prepared runs retain handedness. It does not show spontaneous selection of a character.

| A012, A031, A023 launch | Full, frames with winding | TIME inputs only |
|---|---:|---:|
| A012 alone | 356 | 272 |
| Equal phases | 0 | 0 |
| Phase step +120° | 400 | 399 |
| Phase step −120° | 400 | 399 |

All launches have power 0.75², empty core and unit nonlinear contact strength. The three equal-magnitude launches have identical tile occupations. Their energies need not agree. Samples are 0.02 apart through t=8, with the Study 33 threshold of 10⁻⁸. In both phased full runs the same positive-axis triangle has one fixed sign throughout all samples. No force, lapse, or gravity measurement is inferred.

## Trace and transmission

The product parity involution has trace 13, and its positive projector has trace 17. The single-coordinate mask and parity mask overlap in two gates under the stated q₂ convention. The original 1+4+16 flag's middle grade is another mask. A rank or trace cannot determine which is physically measured. The sixfold operator gives a discrete symmetry of the construction. It supplies neither a 21-step transmission cycle nor a physical time interval.

For W=aP14+b(P3+P4), the weighted ratio is (14a+3b)/(14a−b). Over the reals with nonzero denominator equality to 17/13 requires a=b. Exchange symmetry alone permits more general weights. For arbitrary positive W with nonzero signed denominator, equality is equivalent to tr(W P4)/tr(W)=4/21. In a finite coefficient field, 13 must also be invertible to write 17/13 as a quotient.

The minimal rotation taking the constant unit normal to the dependent-record normal commutes with exchange. The sole nonzero principal angle is arccos √(3/10). The rotation transports masks but does not conjugate the actual physical operator automatically.

As a diagnostic only, take Study 27's periodic vacuum transfer T from B0 to A1, at zero momentum and unit hopping. Let A=V/√192, K=AᵀTA, and W=K†K. For the transported test replace A with UA. No hypothesis of diagonal transmission is used.

| Time | Gate weighted ratio | Transported weighted ratio |
|---|---:|---:|
| 0.25 | 1.300272 | 1.445567 |
| 0.50 | 1.361348 | 1.588352 |
| 1.00 | 1.218860 | 1.284317 |

The leading short-time power coefficient uses Vᵀ(36H)_(A1,B0)V. Its entries are integral. The leading weighted ratio is 331/235 and the block across the parity split has rank two. Thus a 17/13 identity for this particular transmission weight fails already at onset. The interpretation as a strength proportional to α²¹ needs a separate transmission law and physical source. This is a linear periodic test distinct from the nonlinear single-cell winding experiments.

## Reproduce

Run `OPENBLAS_NUM_THREADS=1 python -B gate34.py` from the engine folder for the gate calculations. Run `node audit34.js` to check the sector launches. The broader tests of the signed sixfold step and the full set of 63 nonconstant Walsh columns are in [Cycle](CYCLE34.md) and [Transmission](WEIGHTS34.md).
