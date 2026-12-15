"""Independent curvature checks for signal-only intensity masks with unit gain."""
from pathlib import Path
import csv
import numpy as np
import memory as w


u = np.r_[np.ones(21)/np.sqrt(21), np.zeros(24)]


def mask(k):
    # No source on the two stores.
    return np.r_[np.diag(w.I-k*(w.I-w.origin())), np.zeros(24)]


def derivatives(V, k, size=21):
    """Taylor coefficients of state, normalized power and log power."""
    y = mask(k)
    x = u.copy()
    a = b = np.zeros_like(x)
    for _ in range(21):
        x, a, b = V@x, V@(a+y*x/2), V@(b+y*a/2-y*y*x/8)
    x, a, b = x[:size], a[:size], b[:size]
    f = np.vdot(x, x).real
    slope = 2*np.vdot(x, a).real/f
    curvature = 2*(np.vdot(a, a)+2*np.vdot(x, b)).real/f-slope**2
    return slope, curvature


def excess(V):
    """Return squared norms of signal and memory pieces of the centered sum."""
    v = (mask(0)-mask(1)-4/21)*u
    z = np.zeros_like(v)
    for _ in range(21):
        z = V@(z+v)
    return np.linalg.norm(z[:21])**2, np.linalg.norm(z[21:])**2


if __name__ == '__main__':
    with Path(__file__).with_name('curvature.csv').open('w', newline='') as f:
        out = csv.writer(f, lineterminator='\n')
        out.writerow(['m', 'sign', 'signal_norm2', 'store_norm2', 'slope_E',
                      'curvature_E', 'slope_U', 'curvature_U'])
        for m in (1, 3, 5, 7, 9, 333, 2925):
            for sign in (1, -1):
                V = w.circuit(m, sign)
                out.writerow([m, sign, *excess(V), *derivatives(V, 1), *derivatives(V, 2)])
