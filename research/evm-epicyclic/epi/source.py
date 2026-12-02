"""Fast sampling of the 11 independent DE442s signals.

DE442s stores 14 Chebyshev segments.  Two of them (199->1, 299->2) are
identically zero, and Earth->EMB is an exact scalar multiple of Moon->EMB
(ratio 1/(1+EMRAT)).  Every one of the 105 reference pairs is therefore a
linear combination of 11 signals:

    1..9  planetary system barycenter relative to the SSB
    10    Sun relative to the SSB
    301   Moon relative to Earth center (geocentric Moon)
"""

from functools import lru_cache
from pathlib import Path

import numpy as np
from jplephem.spk import SPK

J2000 = 2451545.0
DAY = 86400.0
KERNEL = Path("/home/user/fielddynamics/evm/de442s.bsp")
SIGNALS = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 301)
NAMES = {
    1: "Mercury bary",
    2: "Venus bary",
    3: "Earth-Moon bary",
    4: "Mars bary",
    5: "Jupiter bary",
    6: "Saturn bary",
    7: "Uranus bary",
    8: "Neptune bary",
    9: "Pluto bary",
    10: "Sun",
    301: "Moon (geocentric)",
}


@lru_cache(maxsize=1)
def kernel():
    k = SPK.open(str(KERNEL))
    return k, {(s.target, s.center): s for s in k.segments}


def span():
    k, _ = kernel()
    s = k.segments[0]
    return float(s.start_second), float(s.end_second)


def emrat_ratio():
    """Earth->EMB = -ratio * Moon->EMB, ratio = 1/(1+EMRAT)."""
    return 1.0 / (1.0 + 81.30056846634162)


def _seg(target, center, et):
    _, segs = kernel()
    out = np.empty((et.size, 3))
    for lo in range(0, et.size, 200_000):
        chunk = et[lo : lo + 200_000]
        out[lo : lo + chunk.size] = segs[(target, center)].compute(J2000, chunk / DAY).T
    return out


def signal(sid, et):
    """XYZ km of one independent signal at ET seconds."""
    et = np.asarray(et, dtype=np.float64)
    if sid == 301:
        m = _seg(301, 3, et)
        return m * (1.0 + emrat_ratio())  # Moon - Earth = m - (-r m)
    return _seg(sid, 0, et)


def body_ssb(body, et, signals):
    """Reconstruct any NAIF body relative to SSB from a dict of signal callables."""
    if body == 0:
        return np.zeros((np.size(et), 3))
    if body in (199, 1):
        return signals[1](et)
    if body in (299, 2):
        return signals[2](et)
    if body == 399:
        return signals[3](et) - emrat_ratio() * signals[301](et)
    if body == 301:
        return signals[3](et) + (1 - emrat_ratio()) * signals[301](et)
    return signals[body](et)


def truth_ssb(body, et):
    """Direct kernel evaluation (reference) of body relative to SSB."""
    et = np.asarray(et, dtype=np.float64)
    if body == 0:
        return np.zeros((et.size, 3))
    if body in (199, 299):
        return _seg(body, body // 100, et) + _seg(body // 100, 0, et)
    if body in (399, 301):
        return _seg(body, 3, et) + _seg(3, 0, et)
    return _seg(body, 0, et)
