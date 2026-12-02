"""Eras: long sub-intervals with smoothly blended overlaps (no hard joins).

A signal is split into E eras with core boundaries c_0 < ... < c_E.  Era k
is fitted on [c_k - ov, c_{k+1} + ov] (clipped to the span), so adjacent
eras both hold on [c - ov, c + ov] around every interior boundary c.  There
the position is (1 - w) r_k + w r_{k+1}, with w a degree-7 smoothstep (C^3):
the blend is continuous with continuous velocity and acceleration, and its
error is bounded by the larger of the two eras' errors.
"""

import numpy as np

from .source import DAY

ERAS = {1: 6, 2: 2, 3: 3, 4: 2, 5: 1, 6: 1, 7: 1, 8: 1, 9: 1, 10: 1, 301: 12}
OVERLAP_DAYS = 365.0


def cores(t0, t1, eras, step):
    n = round((t1 - t0) / step)
    k = np.round(np.linspace(0, n, eras + 1)).astype(int)
    return t0 + k * step


def fit_interval(c, k, t0, t1, step, ov=OVERLAP_DAYS * DAY):
    pad = round(ov / step) * step
    return max(t0, c[k] - pad), min(t1, c[k + 1] + pad)


def smoothstep(u):
    u = np.clip(u, 0.0, 1.0)
    return u**4 * (35 - 84 * u + 70 * u**2 - 20 * u**3)


def evaluate(series, c, t, ov=OVERLAP_DAYS * DAY):
    """Blend era models at epochs t (array).  series[k] is callable on arrays."""
    t = np.asarray(t, dtype=np.float64)
    out = np.zeros((t.size, 3))
    E = len(series)
    for k, S in enumerate(series):
        lo = c[k] - ov if k > 0 else -np.inf
        hi = c[k + 1] + ov if k < E - 1 else np.inf
        m = (t >= lo) & (t <= hi)
        if not m.any():
            continue
        w = np.ones(m.sum())
        tm = t[m]
        if k > 0:  # rising weight on the left overlap
            w *= smoothstep((tm - (c[k] - ov)) / (2 * ov))
        if k < E - 1:  # falling weight on the right overlap
            w *= 1 - smoothstep((tm - (c[k + 1] - ov)) / (2 * ov))
        out[m] += w[:, None] * S(tm)
    return out


def pack_container(cores_et, overlap_days, blobs):
    """EPA1 container: era count, overlap, core boundaries, then era payloads."""
    import struct

    head = struct.pack("<4sId", b"EPA1", len(blobs), overlap_days)
    head += struct.pack(f"<{len(cores_et)}d", *cores_et)
    head += struct.pack(f"<{len(blobs)}I", *map(len, blobs))
    return head + b"".join(blobs)


def unpack_container(data):
    import struct

    magic, E, ov = struct.unpack_from("<4sId", data)
    if magic != b"EPA1":
        raise ValueError("not an EPA1 container")
    pos = 16
    c = struct.unpack_from(f"<{E + 1}d", data, pos)
    pos += 8 * (E + 1)
    lens = struct.unpack_from(f"<{E}I", data, pos)
    pos += 4 * E
    blobs = []
    for n in lens:
        blobs.append(data[pos : pos + n])
        pos += n
    return list(c), ov, blobs
