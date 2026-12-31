"""Check the fluctuation polynomial around equal real condensates in A and B."""
import numpy as np
from scipy.linalg import block_diag
from closure import F, gammas, L, T, R, check

theta = 0.8
sigma_y = np.array([[0, -1j], [1j, 0]])
symbol = F @ gammas[2] @ F.T
# Left multiplication by e_z swaps e_x and -e_xz.
for tilt in (0., np.pi/8, np.pi/4):
    a, b = theta*np.cos(tilt), theta*np.sin(tilt)
    contrast = (R.T - R) @ L / np.sqrt(3)
    upper = a*L + 1j*b*contrast
    h = 1j*(upper - upper.conj().T)
    cell = block_diag(h, h) + np.kron(sigma_y, T)
    check(cell @ np.ones(128), 0.)
    # Both chambers have real uniform amplitude v0/8. Use g=1 and set v0.
    for u in (0.1, 0.4):
        vacuum = np.full(128, np.sqrt(u))
        check(cell @ vacuum + abs(vacuum)**2 * vacuum, u*vacuum)
        shift = u * np.eye(128)
        for k in (0., .01, .5):
            kin = k * block_diag(symbol, symbol)
            bdg = np.block([[cell + kin + shift, shift],
                            [-shift, -(cell - kin).conj() - shift]])
            for sign in (-1, 1):
                d = sign*k
                v = (F[:,1] - sign*F[:,5]) / np.sqrt(2)
                check(symbol @ v, sign*v)
                basis = np.column_stack((v, L @ v, contrast @ v))
                basis = np.vstack((basis, np.zeros_like(basis)))
                Q = block_diag(basis, basis)
                check(Q.T @ Q, np.eye(6))
                reduced = Q.T @ bdg @ Q
                check(bdg @ Q, Q @ reduced)
                for w in (0., -.4, .1j, 1., .3+.1j, .7, -.9):
                    polynomial = w**2*(w*w - d*w - theta**2)**2 - 4*b*b*u*u*(w*w + a*a)
                    check(np.linalg.det(w*np.eye(6) - reduced), polynomial)
                if k == 0 and sign == 1:
                    print(f'tilt={tilt:.5f} u={u} det(-BdG)={np.linalg.det(-reduced).real:.9g}',
                          'frequencies', np.round(np.sort_complex(np.linalg.eigvals(reduced)), 6))
                if tilt == 0:
                    check(reduced[np.ix_([2,5],[0,1,3,4])], 0.)
                    check(reduced[np.ix_([0,1,3,4],[2,5])], 0.)
                else:
                    assert abs(np.linalg.det(reduced)) > 1e-7
print('Condensate checks passed')

# Test both sides of the analytic threshold for the pure chiral tilt at k=0.
critical = np.sqrt(3/32)
assert np.isclose(tilt, np.pi/4)
for ratio in (critical - 1e-4, critical + 1e-4):
    shift = theta*ratio*np.eye(128)
    bdg = np.block([[cell + shift, shift], [-shift, -cell.conj() - shift]])
    growth = np.max(np.linalg.eigvals(Q.T @ bdg @ Q).imag)
    print(f'u/theta={ratio:.8f}, maximum imaginary frequency={growth:.7g}')
    if ratio > critical:
        assert growth > .001
    else:
        assert growth < 1e-9
print('Chiral threshold checks passed')
