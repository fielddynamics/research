"""Standard-library runtime for packed epicyclic series (.epi).

No NumPy: decode with lzma/struct, evaluate with math.  State is the
position (km) and its analytic derivative (km/s):

  r(t) = sum_p c_p T_p(s) + sum_j sum_p T_p(s) [a_jp cos(w_j tau) + b_jp sin(w_j tau)]
  dT_p/dt = p U_{p-1}(s) / h
"""

import lzma
import math
import struct


def _uvarints(buf, pos, n):
    out = []
    for _ in range(n):
        shift = v = 0
        while True:
            b = buf[pos]
            pos += 1
            v |= (b & 0x7F) << shift
            if b < 0x80:
                break
            shift += 7
        out.append(v)
    return out, pos


class EpicycleSeries:
    def __init__(self, blob):
        buf = lzma.decompress(blob)
        if buf[:4] != b"EPI1":
            raise ValueError("not an EPI1 payload")
        self.tc, self.h, q, u = struct.unpack_from("<4d", buf, 4)
        (self.sec, m), pos = _uvarints(buf, 36, 2)
        dk, pos = _uvarints(buf, pos, m)
        self.deg, pos = _uvarints(buf, pos, m)
        k = 0
        self.omega = []
        for d in dk:
            k += d
            self.omega.append(k * u)
        ncols = self.sec + 1 + 2 * sum(d + 1 for d in self.deg)
        cols = []
        for _ in range(3):
            z, pos = _uvarints(buf, pos, ncols)
            cols.append([((v >> 1) ^ -(v & 1)) * q for v in z])
        self.coef = list(zip(*cols))  # rows of (x, y, z)
        self.pmax = max([self.sec, *self.deg]) if self.deg else self.sec
        # column layout: secular, then for each p: cos(lines with deg>=p), sin(...)
        self.layout = []
        for p in range(max(self.deg, default=-1) + 1):
            self.layout.append([j for j, d in enumerate(self.deg) if d >= p])

    def state(self, et):
        s = (et - self.tc) / self.h
        tau = et - self.tc
        T = [1.0, s]
        U = [1.0, 2 * s]
        for _ in range(2, self.pmax + 1):
            T.append(2 * s * T[-1] - T[-2])
            U.append(2 * s * U[-1] - U[-2])
        dT = [0.0] + [p * U[p - 1] / self.h for p in range(1, self.pmax + 1)]
        pos = [0.0, 0.0, 0.0]
        vel = [0.0, 0.0, 0.0]
        coef = self.coef
        for p in range(self.sec + 1):
            c = coef[p]
            for i in range(3):
                pos[i] += c[i] * T[p]
                vel[i] += c[i] * dT[p]
        cs = [math.cos(w * tau) for w in self.omega]
        sn = [math.sin(w * tau) for w in self.omega]
        col = self.sec + 1
        for p, lines in enumerate(self.layout):
            tp, dtp = T[p], dT[p]
            m = len(lines)
            for n, j in enumerate(lines):
                a = coef[col + n]
                b = coef[col + m + n]
                w = self.omega[j]
                c_, s_ = cs[j], sn[j]
                f = a[0] * c_ + b[0] * s_, a[1] * c_ + b[1] * s_, a[2] * c_ + b[2] * s_
                g = -a[0] * s_ + b[0] * c_, -a[1] * s_ + b[1] * c_, -a[2] * s_ + b[2] * c_
                for i in range(3):
                    pos[i] += tp * f[i]
                    vel[i] += dtp * f[i] + tp * w * g[i]
            col += 2 * m
        return pos, vel


def _smooth(u):
    """Degree-7 smoothstep (C^3) and its derivative on [0, 1]."""
    if u <= 0.0:
        return 0.0, 0.0
    if u >= 1.0:
        return 1.0, 0.0
    w = u**4 * (35 - 84 * u + 70 * u * u - 20 * u**3)
    dw = 140 * u**3 * (1 - u) ** 3
    return w, dw


class EpicycleArchive:
    """EPA1 container: eras of EpicycleSeries blended over their overlaps."""

    def __init__(self, data):
        magic, n, ov_days = struct.unpack_from("<4sId", data)
        if magic != b"EPA1":
            raise ValueError("not an EPA1 container")
        pos = 16
        self.cores = struct.unpack_from(f"<{n + 1}d", data, pos)
        pos += 8 * (n + 1)
        lens = struct.unpack_from(f"<{n}I", data, pos)
        pos += 4 * n
        self.eras = []
        for size in lens:
            self.eras.append(EpicycleSeries(data[pos : pos + size]))
            pos += size
        self.ov = ov_days * 86400.0

    def state(self, et):
        if not self.cores[0] <= et <= self.cores[-1]:
            raise ValueError("epoch outside the archive's coverage")
        c, ov, n = self.cores, self.ov, len(self.eras)
        pos, vel = [0.0] * 3, [0.0] * 3
        for k, era in enumerate(self.eras):
            lo = c[k] - ov if k > 0 else -math.inf
            hi = c[k + 1] + ov if k < n - 1 else math.inf
            if not lo <= et <= hi:
                continue
            w, dw = 1.0, 0.0
            if k > 0:
                a, da = _smooth((et - (c[k] - ov)) / (2 * ov))
                w, dw = w * a, dw * a + w * da / (2 * ov)
            if k < n - 1:
                b, db = _smooth((et - (c[k + 1] - ov)) / (2 * ov))
                w, dw = w * (1 - b), dw * (1 - b) - w * db / (2 * ov)
            if w == 0.0 and dw == 0.0:
                continue
            p, v = era.state(et)
            for i in range(3):
                pos[i] += w * p[i]
                vel[i] += w * v[i] + dw * p[i]
        return pos, vel
