"""Study 21. Sender coherence and parity under a relative launch phase."""
import numpy as np

from reference.gfd64.model import c
from mirror20 import SWAP, even

WORDS = np.arange(4)
ANGLES = (0, 45, 90, 180)
FLIP = np.tile(SWAP, 2) + np.repeat([0, 64], 64)

def coherence(z):
    """Normalized reflection overlap, with each sender's initial code removed."""
    tags = np.tile(c, 2)[:, None]
    x = z[:, 1, :128] * (1 - 2 * ((tags == 1) & ((WORDS & 1) != 0)))
    y = z[:, 2, :128] * (1 - 2 * ((tags == 0) & ((WORDS & 2) != 0)))
    y = -y[:, FLIP]
    norms = np.linalg.norm(x, axis=1) * np.linalg.norm(y, axis=1)
    assert np.min(norms) > 1e-8
    return np.sum(x.conj() * y, axis=1) / norms

def measure(angle, depth=2, g=1):
    from relay21 import simulate
    phi = np.deg2rad(float(angle))
    t, z = simulate(depth=depth, phase=phi, duration=12., g=g, step=.05)
    t = np.asarray(t)
    a = coherence(z)
    assert np.max(abs(a[0] - np.exp(1j*phi))) < 1e-10
    assert np.max(abs(a)) < 1 + 1e-10
    if angle in (0, 180):
        assert np.max(abs(a[:, [0,3]] - np.exp(1j*phi))) < 1e-8
        assert np.max(abs(a[:,1] - a[:,2].conj())) < 1e-8
    reads = np.stack([even(z[:,site]) for site in (0,3,13)],axis=1)
    return t, a, reads

def summary(t, a, reads, angle):
    sep = reads[:, :, 1:3].min(axis=2) - reads[:, :, [0,3]].max(axis=2)
    passed = (reads[:, :, 1:3].min(axis=2)>.05)&(reads[:, :, [0,3]].max(axis=2)<=.05)
    return dict(angle=angle, aligned=a[:,0].real.tolist(), quadrature=a[:,0].imag.tolist(),
                visibility=abs(a[:,0]).tolist(), late=a[t>=8].real.mean(axis=0).tolist(),
                last=a[-1].real.tolist(), receive=reads[-1].tolist(),
                maxGap=sep.max(axis=0).tolist(), passCount=passed.sum(axis=0).tolist())

def metadata():
    rows = []
    for angle in ANGLES:
        t, a, reads = measure(angle)
        rows.append(summary(t,a,reads,angle))
    return dict(t=t.tolist(),rows=rows)

def power_contrast(reads):
    return reads[:,:,1]**2 + reads[:,:,2]**2 - reads[:,:,0]**2 - reads[:,:,3]**2

def audit():
    for angle in ANGLES:
        t, a, reads = measure(angle)
        row = summary(t,a,reads,angle)
        print(angle,'deg, max gap',np.round(row['maxGap'],7),'passes',row['passCount'],
              'final C phase',np.round(np.angle(a[-1],deg=True),4),flush=True)
        if angle == 0:
            assert np.max(reads[:,:,[0,3]]) < 1e-9
        if angle == 45:
            assert row['maxGap'][2] < .01
            _,other,reflected = measure(-angle)
            ix = [0,2,1,3]
            assert abs(other-a[:,ix].conj()).max() < 1e-7
            assert abs(reflected-reads[:,:,ix]).max() < 1e-7
        if angle in (90,180):
            assert max(row['maxGap']) < 1e-10
        if angle == 90:
            print('Native contrast peaks',abs(power_contrast(reads)).max(axis=0),flush=True)
    _,_,linear = measure(0,g=0)
    reference = power_contrast(linear)
    assert reference.max() > .01
    for angle in (45,90,180):
        _,_,linear = measure(angle,g=0)
        assert np.max(abs(power_contrast(linear)-np.cos(np.deg2rad(angle))*reference)) < 1e-8
    t,a,reads = measure(90,depth=3)
    row = summary(t,a,reads,90)
    print('41 cells, quadrature',row['maxGap'],np.angle(a[-1],deg=True),flush=True)
    assert max(row['maxGap']) < .01
    assert abs(a[-1,0].real) < .5
    print('PASS sender phase, reflection, phase-sensitive parity and boundary control')

if __name__=='__main__':
    audit()
