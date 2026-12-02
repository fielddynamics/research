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
