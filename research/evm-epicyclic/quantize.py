"""Quantize saved epicyclic fits to an error budget and validate decoded models.

    python quantize.py --fits fits --out packed --budget-m 0.25 1 2 ...
"""

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from epi import codec, eras  # noqa: E402
from epi.fit import Series, correct  # noqa: E402
from epi.source import DAY, NAMES, signal, span  # noqa: E402
from fit_signals import STEP_DAYS, cheb_nodes, edge_epochs  # noqa: E402


def load(path):
    z = np.load(path)
    return Series(float(z["tc"]), float(z["h"]), int(z["secular_deg"]),
                  z["omega"].copy(), z["deg"].astype(int).copy(), z["coef"].copy())


def max_err(S, t, x):
    return float(np.linalg.norm(S(t) - x, axis=1).max())


def quantized(S, q):
    Q = Series(S.tc, S.h, S.secular_deg, S.omega, S.deg, np.round(S.coef / q) * q)
    return Q


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sids", type=int, nargs="+")
    ap.add_argument("--fits", type=Path, default=Path("fits"))
    ap.add_argument("--out", type=Path, default=Path("packed"))
    ap.add_argument("--budget-m", type=float, default=0.25)
    ap.add_argument("--freq-sub", type=int, default=codec.FREQ_SUB)
    a = ap.parse_args()
    codec.FREQ_SUB = a.freq_sub
    a.out.mkdir(parents=True, exist_ok=True)
    t0, t1 = span()
    budget = a.budget_m / 1000
    for sid in a.sids:
        info = json.loads((a.fits / f"{sid}.eras.json").read_text())
        c = info["cores_et"]
        step = info.get("step_days", STEP_DAYS[sid]) * DAY
        blobs, rows = [], []
        clock = time.time()
        for k in range(info["eras"]):
            S = load(a.fits / f"{sid}.{k}.npz")
            e0, e1 = eras.fit_interval(np.array(c), k, t0, t1, step)
            t = e0 + np.arange(round((e1 - e0) / step) + 1) * step
            te = np.concatenate([edge_epochs(e0, e1, step), cheb_nodes(e0, e1)])
            t = np.concatenate([t, te])
            x = signal(sid, t)
            codec.round_frequencies(S)  # lines stay sorted; coefficients anchor the refit
            correct(S, t, x, rounds=2, n_fixed=te.size)
            rng = np.random.default_rng(2000 + sid + 31 * k)
            ts = np.concatenate([rng.uniform(e0, e1, 40_000), [e0, e1],
                                 e0 + rng.uniform(0, 64 * DAY, 2000), e1 - rng.uniform(0, 64 * DAY, 2000)])
            xs = signal(sid, ts)
            e_float = max_err(S, ts, xs)
            lo, hi = -9.0, -1.0  # log10 km: largest step whose selection max stays in budget
            for _ in range(14):
                mid = 0.5 * (lo + hi)
                if max_err(quantized(S, 10**mid), ts, xs) <= budget * 0.9:
                    lo = mid
                else:
                    hi = mid
            q = 10**lo
            blobs.append(codec.pack(quantized(S, q), q))
            rows.append({"era": k, "lines": int(S.omega.size), "cols": int(S.ncols), "q_m": q * 1e3,
                         "float_selection_max_m": e_float * 1e3, "bytes": len(blobs[-1])})
        data = eras.pack_container(c, info["overlap_days"], blobs)
        (a.out / f"{sid}.epa").write_bytes(data)
        D = [codec.unpack(b) for b in blobs]
        rng = np.random.default_rng(3000 + sid)
        th = np.concatenate([rng.uniform(t0, t1, 200_000), [t0, t1],
                             t0 + rng.uniform(0, 64 * DAY, 5000), t1 - rng.uniform(0, 64 * DAY, 5000)])
        e = np.linalg.norm(eras.evaluate(D, c, th, info["overlap_days"] * DAY) - signal(sid, th), axis=1)
        m = {"sid": sid, "name": NAMES[sid], "eras": rows, "bytes": len(data),
             "holdout_max_m": float(e.max() * 1e3), "holdout_rms_m": float(np.sqrt((e**2).mean()) * 1e3),
             "endpoint_max_m": float(e[200_000:200_002].max() * 1e3),
             "seconds": round(time.time() - clock, 1)}
        print(json.dumps(m), flush=True)
        (a.out / f"{sid}.json").write_text(json.dumps(m, indent=1))


if __name__ == "__main__":
    main()
