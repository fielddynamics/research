# 1. Paired geometry and exact evolution

## 1.1 What is paired?

Use the four tetrahedral signs s_i=(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1), with the corresponding opposite signs in the other chamber. In the Stage IX port convention, i labels a face normal and j labels its tile; j=i is central and the other three labels are lateral. Pair each tile with its inverted counterpart. This is an address convention, not a new claim of physical spatial contact. The two chambers carry complex amplitudes A_ij and B_ij. Proof 23 supplies the fourfold recursive face/child address organization; H36 does not yet implement the next 64-pair refinement. In particular, the 16+16 tile amplitudes cannot be replaced by 16 numbers without losing the odd sector.

Define p=(A+B)/sqrt(2), m=(A-B)/sqrt(2). The four Origin coordinates are a scalar a and vector b. Under the inherited inversion representation, p,a are even and m,b are odd. Thus the complete decomposition has dimensions 17 and 19.

## 1.2 Actual tile couplings

Let e_i be standard basis vectors in R^4, J the all-ones 4x4 matrix. Reading the inherited graph in paired order gives the same within-chamber block in both chambers,

$$L=I_4\otimes(I_4-J),$$

and symmetric cross-chamber block N with face-by-face subblocks

$$N_{ik}=\begin{cases}0&i=k,\\-(e_i+e_k)(e_i+e_k)^T&i\ne k.\end{cases}$$

These are exact: L has 24 unordered bonds per chamber (six per face, four faces); N has 48 A-to-B bonds; the Origin adds 32 signed bonds, giving 128 total. In particular, matching face labels does **not** mean that the A_i and B_i tile blocks have a direct hopping bond. Distinct face labels are coupled in the native graph. An abstract paired face is a register, not an isolated two-oscillator subsystem.

![Tile blocks](figures/paired-blocks.svg)

## 1.3 Paired equations

Define the selector (Da)_ij=delta_ij a, and (Sb)_ij=delta_ij s_i dot b (S here denotes the embedded selector, not the 4x3 sign matrix). Direct transformation of i psi_dot=H psi yields

$$i\dot p=(L+N)p-\sqrt2 Da,\quad i\dot a=-\sqrt2\sum_i p_{ii},$$

$$i\dot m=(L-N)m-\sqrt2 Sb,\quad i\dot{\mathbf b}=-\sqrt2\sum_i s_i m_{ii}.$$

The plus/minus sectors are autonomous for the isolated linear cell. They need not remain separate under arbitrary external excitation, a nonlinear background or a symmetry-breaking coupling.

## 1.4 The Origin does not simply read all four pairs in the same way

The four sign records are the rows of T=[1,s], with T^T T=4I. With c+ and c- the central pair arrays, the Origin reads the common coefficient of c+ and the three contrast coefficients of c-. The even directional contrasts and the odd common coefficient do not couple directly to the Origin. This is an exact *instantaneous* statement; full dynamical observability is determined separately in the next chapter. The four face labels are equivalent under simultaneous permutation of i,j. Calling a face TIME introduces a selection not made by the isolated Hamiltonian. The collective scalar is not automatically the amplitude of that face.

## 1.5 Links to the coupling polynomial and recursive read

The normalized four-way Walsh read decomposes a four-face register into one common and three contrasts. The recursive 4→16→64 address dictionary and f(4,s)=17+4s are different algebraic structures. This exact reduction connects the first of these to dynamics but does not equate its parity dimensions, Krylov dimensions or resonance counts with the polynomial's values. A later investigation can lift the same indexing to the deeper Triforce channels and examine whether their spectral operators are compatible with the Proof 26 contrast flag.
