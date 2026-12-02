"""Integer packing of an epicyclic series.

Frequencies are stored as integers in units of  res/FREQ_SUB  where
res = 2*pi/(span length).  The series is refit after rounding the
frequencies, so the rounding costs nothing: a frequency offset smaller
than the span resolution is a slow phase drift, which the slow
modulation (Chebyshev) terms absorb.

Coefficients are rounded to a uniform absolute step q (km).  Every basis
function is bounded by 1 in magnitude, so the worst-case quantization
error per coordinate is at most K*q/2, and statistically ~ q*sqrt(K/12).

Layout (all little-endian), then LZMA over the whole stream:
  header: magic 'EPI1', tc (f8), h (f8), q (f8), freq_unit (f8),
          secular_deg, M, then M freq ints and M degrees as varints,
  coefficients: zigzag varints, column-major by coordinate, ordered by
          (modulation degree, line) so magnitudes fall smoothly.
"""

import lzma
import struct

import numpy as np

from .fit import Series

FREQ_SUB = 1 << 16


def _uvarint(values, out):
    for v in values:
        v = int(v)
        while v >= 0x80:
            out.append((v & 0x7F) | 0x80)
            v >>= 7
        out.append(v)


def _zigzag(v):
    v = np.asarray(v, dtype=object)
    return [(int(x) << 1) ^ (int(x) >> 127) if x < 0 else int(x) << 1 for x in v]


def _unzigzag(u):
    return (u >> 1) ^ -(u & 1)


def _read_uvarint(buf, pos, n):
    vals = []
    for _ in range(n):
        shift = 0
        v = 0
        while True:
            b = buf[pos]
            pos += 1
            v |= (b & 0x7F) << shift
            if b < 0x80:
                break
            shift += 7
        vals.append(v)
    return vals, pos


def freq_unit(S):
    return (2 * np.pi / (2 * S.h)) / FREQ_SUB


def round_frequencies(S):
    """Snap frequencies to the integer grid; coefficients are kept as the
    anchor for a refit (the layout is unchanged when no lines collide)."""
    u = freq_unit(S)
    k = np.round(S.omega / u).astype(np.int64)
    if np.unique(k).size != k.size:
        raise ValueError("frequency grid too coarse: two lines collide")
    S.omega = k * u
    return S


def pack(S, q):
    out = bytearray(b"EPI1")
    u = freq_unit(S)
    k = np.round(S.omega / u).astype(np.int64)
    assert np.allclose(k * u, S.omega, rtol=0, atol=u * 1e-6)
    out += struct.pack("<4d", S.tc, S.h, q, u)
    _uvarint([S.secular_deg, S.omega.size], out)
    _uvarint(np.diff(np.concatenate([[0], k])), out)  # frequencies sorted
    _uvarint(S.deg, out)
    ints = np.round(S.coef / q).astype(np.int64)
    for axis in range(3):
        _uvarint(_zigzag(ints[:, axis]), out)
    return lzma.compress(bytes(out), preset=9 | lzma.PRESET_EXTREME)


def unpack(blob):
    buf = lzma.decompress(blob)
    assert buf[:4] == b"EPI1"
    tc, h, q, u = struct.unpack_from("<4d", buf, 4)
    pos = 36
    (sec, M), pos = _read_uvarint(buf, pos, 2)
    dk, pos = _read_uvarint(buf, pos, M)
    deg, pos = _read_uvarint(buf, pos, M)
    S = Series(tc, h, sec, np.cumsum(np.array(dk, dtype=np.int64)) * u, np.array(deg, dtype=int))
    K = S.ncols
    coef = np.empty((K, 3))
    for axis in range(3):
        z, pos = _read_uvarint(buf, pos, K)
        coef[:, axis] = _unzigzag(np.array(z, dtype=object)).astype(np.float64) * q
    S.coef = coef
    return S


def sort_lines(S):
    order = np.argsort(S.omega)
    S.omega = S.omega[order]
    S.deg = S.deg[order]
    S.coef = None
    return S
