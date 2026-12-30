"""Proof 35 intensity perturbations of a forced Singer circuit in the periodic vacuum."""
from fractions import Fraction
import json
from math import pi
import numpy as np
from scipy.linalg import expm

from gravity_units import H, transfer
from reference.gfd64.model import chi
from singer27 import readout

Q, C, grade = readout()
N = len(grade)
E = (grade != 2).astype(int)
U = 2*E - 1
signed = Q.T @ chi / np.sqrt(24)
assert abs(signed @ signed - 1) < 1e-13
assert np.flatnonzero(grade == 2).tolist() == [1, 4, 14, 16]


def circuit(A, mask):
    """Compute the return and twice its amplitude derivative, also over integers."""
    R = np.eye(N, dtype=A.dtype)
    D = np.zeros_like(R)
    for _ in range(N):
        D = A @ (D + mask[:, None] * R)
        R = A @ R
    return R, D


def blocked(A):
    for j in range(N):
        yield np.linalg.matrix_power(A * (np.arange(N) != j), N)


def onset(h):
    # F = sqrt(192) Q and h36 = 36 H. Each first-order factor is -i t / 36 times B.
    F = np.rint(np.sqrt(192)*Q).astype(int)
    np.testing.assert_array_equal(F.T @ F, 192*np.eye(N))
    h36 = np.rint(h*36).astype(int)
    np.testing.assert_array_equal(h*36, h36)
    B = F.T @ h36[132:196, 64:128] @ F
    assert (B % 192 == 0).all()
    second = F.T @ h36[132:196] @ h36[:, 64:128] @ F
    zeros = B.diagonal() == 0
    assert zeros.sum() == 12 and np.all(second.diagonal()[zeros] != 0)
    A = C @ (B // 192).astype(object)
    R, D = circuit(A, E)
    norm = (R*R).sum()
    ratios = [Fraction((b*b).sum(), norm) for b in blocked(A)]
    slope = Fraction((R*D).sum(), norm)
    assert min(ratios) > 0 and slope != 17
    assert np.any(R - np.diag(R.diagonal()))
    return dict(routedOrder=2*N, routedCoefficient=str(Fraction(norm, N*36**(2*N))),
                logSlopeE=str(slope), logSlopeEValue=float(slope),
                blockedLeadingRatios=list(map(float, ratios)),
                diagonalOrders=(1+zeros).tolist(), diagonalOrder=int(2*(N+zeros.sum())))


def readings(R, D):
    # Diagonal of Re(R* D) with * denoting adjoint, plus a coherent signed launch.
    return np.r_[np.sum((R.conj()*D).real, axis=0), np.vdot(R@signed, D@signed).real]


def measure(T, ref):
    A = C @ T
    R, dE = circuit(A, E)
    _, dU = circuit(A, U)
    p = readings(R, R)
    e, u = readings(R, dE), readings(R, dU)
    np.testing.assert_allclose(2*e-u, N*p, rtol=1e-11, atol=0)
    mean = p[:N].mean()
    fractions = [np.linalg.norm(b)**2 / (N*mean) for b in blocked(A)]
    return dict(mean=mean, logSlopeE=e[:N].mean()/mean, logSlopeU=u[:N].mean()/mean,
                calibrated=e[:N].mean()/ref, signed=p[-1], signedCalibrated=e[-1]/ref,
                basis=p[:N].tolist(), basisCalibrated=(e[:N]/ref).tolist(),
                blockedFractions=fractions, scalarResidual=np.linalg.norm(R-np.trace(R)/N*np.eye(N))/np.linalg.norm(R))


def audit(T, stats, ref):
    # Independent five-point stencil on full intensity using the matrix power.
    step = 1e-4
    def sample(Y, j):
        M = np.linalg.matrix_power(C @ T @ np.diag(np.sqrt(1+j*step*Y)), N)
        return np.r_[np.linalg.norm(M, axis=0)**2, np.linalg.norm(M@signed)**2]
    def diff(Y):
        return (sample(Y,-2) - 8*sample(Y,-1) + 8*sample(Y,1) - sample(Y,2))/(12*step)

    p = sample(E, 0)
    np.testing.assert_allclose(p, np.r_[stats['basis'], stats['signed']], rtol=1e-9, atol=0)
    np.testing.assert_allclose(diff(E)/ref, np.r_[stats['basisCalibrated'],stats['signedCalibrated']],
                               rtol=1e-8, atol=0)
    np.testing.assert_allclose(diff(U)[:N].mean()/stats['mean'], stats['logSlopeU'], rtol=1e-8, atol=0)


def metadata():
    I = np.eye(N)
    R, D = circuit(C, U)
    np.testing.assert_array_equal(R, I)
    np.testing.assert_array_equal(D, 13*I)
    ref = float(np.trace(R.T@D)/N)
    audit(I, measure(I, ref), ref)
    h = H(1., np.zeros(3)).real
    rows = []
    for t in (pi/4, 1., pi/2, pi):
        K = Q.T @ transfer(1., t) @ Q
        direct = Q.T @ expm(-1j*t*h)[132:196, 64:128] @ Q
        mixed = measure(K, ref)
        diag = measure(np.diag(K.diagonal()), ref)
        audit(direct, mixed, ref)
        audit(np.diag(direct.diagonal()), diag, ref)
        product = abs(K.diagonal().prod())**2
        np.testing.assert_allclose([diag['mean']/product, diag['logSlopeE'], diag['logSlopeU'],
                                    diag['calibrated']/product], [1, 17, 13, 17/13], rtol=1e-12, atol=0)
        assert max(diag['blockedFractions']) == 0 and diag['scalarResidual'] < 1e-12
        assert min(mixed['blockedFractions']) > 0 and mixed['scalarResidual'] > .1
        rows.append(dict(t=t, routed=mixed, diagonal=diag, determinantPower=abs(np.linalg.det(K))**2))
    return dict(transparentSlopeU=ref, onset=onset(h), rows=rows)


if __name__ == '__main__':
    print(json.dumps(metadata(), indent=2, allow_nan=False))
