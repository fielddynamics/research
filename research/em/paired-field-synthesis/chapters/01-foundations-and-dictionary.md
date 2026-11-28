# 01 — Four coupled faces: foundations and dictionary

[Contents](../README.md) · Next: [Paired-face Hamiltonian](02-paired-face-hamiltonian.md)

The canonical sign matrix of `gfd_algebra.py` gives four directions $s_i=(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)$. They satisfy $\sum_i s_i=0$, $s_i\cdot s_j=4\delta_{ij}-1$ and $\sum_i s_i s_i^T=4I_3$. Their negatives complete the eight cube vertices. The cube itself has six square faces; the two tetrahedra have eight triangular faces in total. These must not be conflated.

![Four paired registers](../figures/four-pairs.svg)

## Three levels of organization [T/D]

| Object | Count | Meaning |
|---|---:|---|
| Tetrahedral roots | 2 | Opposite geometric representatives |
| Tetrahedral faces | 8 | Four per root |
| Corresponding face pairs | 4 | Inversion-paired addresses |
| First-level paired Triforce channels | 16 | $(i,j)$, central $j=i$, lateral $j\ne i$ |
| Next-level paired subchannels | 64 | $(i,j,k)$, as in Proof 23 |
| H36 tile amplitudes | 32 | Two independent complex values at each first-level paired port address |
| Origin | 4 | One scalar and three polar coordinates, at one position |

**Port-side labels are not geometric ownership.** In the native fixture a port indexed by $s_i$ contains three lateral tiles touching that apex and the central triangle at $s_i/3$ from the opposite geometric tetrahedron. For the four A-side ports the central indices are 29,25,21,17 (B-origin triangles); for B-side ports they are 13,9,5,1 (A-origin triangles). The pairing by inversion remains exact. Thus A/B in the paired Hamiltonian denote port-side groups; original geometric chamber signs are tracked separately in Chapter 04. This distinction was found in the consolidation audit.

The four face pairs constitute an indexing architecture. Pairing does not collapse two complex chamber values into one, nor does it place the proposed physical TetB chamber inside ordinary spacetime. The drawings are algebraic diagrams.

## Where H36 comes from [D]

Stage IX ([original note](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/COUPLED_FIELD_ORIGINS.md)) retains the 33 geometric positions (24 lateral triangles, eight central triangles and the centre O) and all 104 original graph bonds. It expands the scalar coordinate at O to $(a,b_x,b_y,b_z)$, adding 24 signed coordinate couplings. The 36-dimensional Hamiltonian is real symmetric with zero diagonal and 128 undirected bonds, including the signed Origin links. The chosen equal-magnitude hopping weights are a model premise. The separate Stage VII nonlinear graph has different weights and a scalar centre; neither is derived uniquely by the geometric proofs.

The four face-normal rows $T_i=(1,s_i)$ form a Hadamard matrix, $T^TT=4I$. The corresponding eight rows give $8I$. This is why the four-component read is geometrically natural without implying that it is already a physical Lorentz tetrad. Proof 23 establishes recursive refinement, Proofs 24–25 establish closure-frame equivalences, and Proof 26 develops finite recursive registration and a conditional determinant response. None uniquely fixes H36 as physical dynamics.

## Algebraic conventions

The discrete polynomial $f(K,s)=1+sK+K^2$ uses $s=-1,0,+1$ as a state label. Its continuous phase extension is $f(4,\theta)=17+4e^{i\theta}$. The partition $\mu=x/(1+x)$ obeys exchange duality. These are inherited algebraic relationships, not labels for every eigenmode of H36. The 21-dimensional Origin-invisible subspace, the 21 reader count $1+4+16$, and Proof 26's invariant contrast space must be connected by a map before they can be identified.

**Reproduce:** tests 01–02 in [the synthesis suite](../tests/test_paired_synthesis.py), plus the original paired verifier. See [sources](../SOURCES.md).
