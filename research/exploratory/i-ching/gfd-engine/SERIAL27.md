# Does a forced cycle return the Proof 35 response?

Even with the Singer route supplied, **blocking one direction leaves power in every one of 21 trials** at each sampled time. Removing all off-diagonal amplitudes restores complete extinction and the trace formula. That removal changes the device.

## Measurement

Use unit hopping and zero momentum in the resolved periodic vacuum, with physical addresses ordered (f,c,u). In the [Proof 35](https://github.com/fielddynamics/research/blob/main/proofs/hadamard-gravity/proof.tex) contrast order, let K = Qᵀ exp(−itH)[A1,B0] Q. Test T = K and a control T = diag(K) retaining only the complex diagonal. Each step applies a mask, transmits, then advances by C. The projection, relaunch into B0 and routing are imposed at every step. One uninterrupted evolution for 21t is a different experiment.

For mask Y use R(e) = [C T (I + eY)^{1/2}]²¹ and measure the total output power for a unit launch. The table gives the equal incoherent average F = ‖R‖²_F / 21. This average extends the measurement to a mixing device where input choice matters. E is one except at positions 1, 4, 14 and 16 where it is zero. U = 2E − I. The transparent reference T = I has F′_U = 13 exactly. The calibrated response B is F′_E / 13. The two middle slope columns give F′_Y / F at e = 0.

| t | Routed F | E slope | U slope | Routed B | Diagonal B | Blocked F / F, min to max |
|---|---:|---:|---:|---:|---:|---:|
| π/4 | 1.78652e−26 | 14.22022 | 7.44045 | 1.95421e−26 | 1.94576e−64 | 0.0009773 to 1.09428 |
| 1 | 1.58740e−27 | 14.44683 | 7.89366 | 1.76407e−27 | 4.95070e−58 | 0.00007894 to 2.58301 |
| π/2 | 2.56030e−24 | 15.85892 | 10.71785 | 3.12335e−24 | 8.70732e−51 | 0.001854 to 0.98846 |
| π | 2.42274e−16 | 16.77581 | 12.55162 | 3.12642e−16 | 3.77937e−46 | 0.00003575 to 3.22509 |

Each block zeros one input column of T on every pass. At t = 1, blocking input 9 increases the return, consistent with removing destructive interference. At the same time the coherent signed launch χ/√24 gives B = 7.85764e−29. The unperturbed matrix differs from its best scalar approximation by 99.51% in relative Frobenius norm. The determinant power |det K|² = 2.38282e−63 differs from both the routed F and the diagonal F = 3.78583e−58.

For the diagonal control every launch gives F = ∏ᵢ |Kᵢᵢ|², slopes 17 and 13 and B = (17/13)F. Using that same device in both slopes would cancel F. Recovering the Paper 07 strength still requires the geometric mean of those intensities to equal α.

## Short-time certificate

Let W = √192 Q and J = Wᵀ (36H)[A1,B0] W / 192, both integer matrices. For A = CJ the leading term in the routed return is (−it/36)²¹ A²¹. Direct integer powers have nonzero off-diagonal entries. Even after deleting any one input column, each resulting power is nonzero. Thus the routed and all blocked mean powers start at order 42. For the diagonal control nine amplitudes start at order one. The other twelve have vanishing linear coefficient and nonzero quadratic coefficient from Wᵀ [(36H)²][A1,B0] W. Its mean power starts at order 66.

For R = A²¹ compute D = 2∂ₑR by starting at (I,0) and iterating (R,D) ↦ (AR, A(D + YR)). Then F′_Y / F = Re tr(R†D) / ‖R‖²_F. With the integer leading matrix, the limiting E slope is exactly a rational number with value 14.78191833 to eight decimals. This excludes an identity in time. Isolated coincidences remain possible.

Run `OPENBLAS_NUM_THREADS=1 python -B serial27.py`. The JSON includes the rational coefficients, all single-block ratios and individual launches. For the finite-time tests, direct matrix exponentiation and five-point intensity differences at spacing 0.0001 independently check the eigensum and derivative recurrence. The E slopes for all 21 launches and χ agree within relative tolerance 10⁻⁸.
