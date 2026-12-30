"""Paper 07 breadth, redundant local readings and uncalibrated transmission."""
from fractions import Fraction
import json
from math import pi
import numpy as np
from scipy.linalg import expm
from reference.gfd64.model import full, T, chi


def proposal(k, d):
    inv = 1 + 2*k*(k*k+1) + Fraction(1, k*(k+d))
    # CODATA 2022 central values. The rates reuse electromagnetic information.
    x, ux = 137.035999177, 0.000000021
    c, h, me, re = 299792458, 6.62607015e-34, 9.1093837139e-31, 2.8179403205e-15
    rate_ratio = (c/re)/(me*c*c/h)
    assert abs(rate_ratio/(2*pi*x)-1) < 1e-9
    return dict(inverseFraction=str(inv), alphaFraction=str(1/inv),
                inverse=float(inv), alpha=float(1/inv),
                codata2022Inverse=x, codata2022Uncertainty=ux,
                inverseErrorInReportedUncertainties=(float(inv)-x)/ux,
                alphaErrorPPM=1e6*(x/float(inv)-1),
                inverseErrorPPM=1e6*(float(inv)/x-1),
                inverseFromRates=rate_ratio/(2*pi))


def local(h):
    # The dyadic entries give an exactly representable diagonal Gram matrix.
    w = h[:128,128:]
    frames = [np.unique(block[block.any(axis=1)],axis=0) for block in np.split(w,2)]
    f = np.vstack(frames)
    assert np.array_equal(f.T@f, 2*np.eye(4))
    assert np.array_equal(w.T@w, 8*np.eye(4))
    e = np.eye(len(h))
    read = np.vstack([e[:128], f@e[128:], e[128]])
    assert np.array_equal(read.T@read, np.diag([1]*128+[3]+[2]*3))
    # Normalized weights of unordered pairs of distinct face directions.
    p = (f@f.T)[np.triu_indices(len(f),1)]**2
    assert np.count_nonzero(p)==16 and np.all(p[p>0]==.25)
    normalized = p/p.sum()
    return dict(rows=len(read), rank=len(h), gramMultiplicities={"1":128,"2":3,"3":1},
                unorderedPairs=len(p), nullPairs=int(sum(p==0)),
                activePairWeight=float(normalized.max()), meanPairWeight=float(normalized.mean()),
                inverseByChosenRule=len(read)+float(normalized.mean()))


def transmission(h):
    # Equal incoherent mixture of unit surface launches, zero initial Origin.
    dark = np.r_[chi,chi,np.zeros(4)]
    assert np.array_equal(h@dark,dark)
    rows = []
    for t in (0., .1, .5, 1.):
        u = expm(-1j*t*h)
        k = u[128:,:128]
        power = k@k.conj().T
        assert np.linalg.norm(power+u[128:,128:]@u[128:,128:].conj().T-np.eye(4))<1e-12
        assert np.linalg.norm(k@dark[:128])<1e-12
        eig = np.linalg.eigvalsh(power)
        rows.append(dict(time=t,powerEigenvalues=eig.tolist(),extraZeros=124,
                         meanOriginPower=float(eig.sum()/128),
                         meanScalarPower=float(power[0,0].real/128)))
    return rows


def metadata():
    h = full()
    read, samples = local(h), transmission(h)
    paper = proposal(*T.shape)
    assert paper['inverse']==read['inverseByChosenRule']
    assert paper['alphaFraction']=='28/3837'
    return dict(paper=paper, localRead=read, surfaceToOrigin=samples)


if __name__ == '__main__':
    print(json.dumps(metadata(), indent=2, allow_nan=False))
