"""Fit one signal over a sub-interval ("era") of the kernel span.

    python fit_era.py 301 --start-year 0 --years 25 --step-days 0.5 --out fits_moon
"""

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from epi.fit import fit  # noqa: E402
from epi.source import DAY, NAMES, signal, span  # noqa: E402
from fit_signals import cheb_nodes, edge_epochs, save  # noqa: E402

YEAR = 365.25 * DAY

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("sid", type=int)
    ap.add_argument("--start-year", type=float, default=0)
    ap.add_argument("--years", type=float, default=25)
    ap.add_argument("--step-days", type=float, default=0.5)
    ap.add_argument("--target-m", type=float, default=0.08)
    ap.add_argument("--fit-ratio", type=float)
    ap.add_argument("--out", type=Path, default=Path("fits_era"))
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    k0, k1 = span()
    t0 = k0 + a.start_year * YEAR
    t1 = min(k1, t0 + a.years * YEAR)
    step = a.step_days * DAY
    n = int((t1 - t0) // step)
    t1 = t0 + n * step  # era end on the grid
    t = t0 + np.arange(n + 1) * step
    te = np.concatenate([edge_epochs(t0, t1, step), cheb_nodes(t0, t1, 800)])
    clock = time.time()
    S = fit(t, signal(a.sid, t), target_km=a.target_m / 1000, verbose=True,
            fit_ratio=a.fit_ratio, edge=(te, signal(a.sid, te)),
            log=lambda m: print(m, flush=True))
    secs = time.time() - clock
    rng = np.random.default_rng(5)
    th = np.concatenate([rng.uniform(t0, t1, 100_000), [t0, t1]])
    e = np.linalg.norm(S(th) - signal(a.sid, th), axis=1)
    m = {"sid": a.sid, "name": NAMES[a.sid], "era_et": [t0, t1], "lines": int(S.omega.size),
         "cols": int(S.ncols), "fit_seconds": round(secs, 1),
         "holdout_max_m": float(e.max() * 1e3), "holdout_rms_m": float(np.sqrt((e**2).mean()) * 1e3)}
    print(json.dumps(m), flush=True)
    save(a.out / f"{a.sid}{a.tag}.npz", S)
    (a.out / f"{a.sid}{a.tag}.json").write_text(json.dumps(m, indent=1))
