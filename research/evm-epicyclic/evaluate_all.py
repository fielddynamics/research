"""Validate decoded epicyclic signals on all 14 DE442s targets and 105 pairs.

    python evaluate_all.py --packed packed --out results.json

Truth is direct jplephem evaluation of the original kernel segments.
Epochs: seeded uniform random epochs over the full span (none on any
training grid) plus both kernel endpoints.
"""

import argparse
import itertools
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from epi import codec, eras  # noqa: E402
from epi.source import SIGNALS, body_ssb, span, truth_ssb  # noqa: E402

TARGETS = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 199, 299, 301, 399)
LOCAL_REF = {10: 0, 301: 399}  # others are Sun-relative in the EVM catalogue


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--packed", type=Path, required=True)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--epochs", type=int, default=50_000)
    a = ap.parse_args()
    blobs = {sid: (a.packed / f"{sid}.epa").read_bytes() for sid in SIGNALS
             if (a.packed / f"{sid}.epa").exists()}
    series = {}
    for sid, b in blobs.items():
        c, ov, parts = eras.unpack_container(b)
        D = [codec.unpack(p) for p in parts]
        series[sid] = (lambda D, c, ov: (lambda t: eras.evaluate(D, c, t, ov * 86400.0)))(D, c, ov)
    t0, t1 = span()
    rng = np.random.default_rng(424242)
    et = np.concatenate([[t0, t1], rng.uniform(t0, t1, a.epochs),
                         t0 + rng.uniform(0, 64 * 86400.0, 2000), t1 - rng.uniform(0, 64 * 86400.0, 2000)])
    clock = time.time()
    cache = {}
    sig = {sid: (lambda sid, f: (lambda t: cache.setdefault(sid, f(t))))(sid, f) for sid, f in series.items()}
    need = {1: {1}, 2: {2}, 199: {1}, 299: {2}, 3: {3}, 399: {3, 301}, 301: {3, 301}}
    targets = tuple(b for b in TARGETS if need.get(b, {b}) <= blobs.keys() and LOCAL_REF.get(b, 10) in (0, *blobs, 399))
    targets = tuple(b for b in targets if LOCAL_REF.get(b, 10) == 0 or need.get(LOCAL_REF.get(b, 10), {LOCAL_REF.get(b, 10)}) <= blobs.keys())
    model = {b: body_ssb(b, et, sig) for b in targets}
    model[0] = np.zeros((et.size, 3))
    eval_s = time.time() - clock
    truth = {b: truth_ssb(b, et) for b in targets}
    truth[0] = np.zeros((et.size, 3))
    rows = {}
    for b in targets:
        ref = LOCAL_REF.get(b, 10)
        local = np.linalg.norm((model[b] - model[ref]) - (truth[b] - truth[ref]), axis=1)
        ssb = np.linalg.norm(model[b] - truth[b], axis=1)
        rows[b] = {"local_ref": ref, "local_max_m": float(local.max() * 1e3),
                   "local_rms_m": float(np.sqrt((local**2).mean()) * 1e3),
                   "ssb_max_m": float(ssb.max() * 1e3), "endpoint_local_max_m": float(local[:2].max() * 1e3)}
    worst = (0.0, None)
    for p, q in itertools.combinations((0, *targets), 2):
        e = np.linalg.norm((model[p] - model[q]) - (truth[p] - truth[q]), axis=1).max() * 1e3
        if e > worst[0]:
            worst = (float(e), f"{p}/{q}")
    total = sum(map(len, blobs.values()))
    out = {"epochs": int(et.size), "signal_bytes": {str(k): len(v) for k, v in blobs.items()},
           "total_bytes": total, "targets": {str(k): v for k, v in rows.items()},
           "targets_evaluated": len(targets), "pairs_evaluated": len(targets) * (len(targets) + 1) // 2,
           "worst_pair_m": worst[0], "worst_pair": worst[1],
           "batch_eval_seconds_all_signals": round(eval_s, 2)}
    print(json.dumps(out, indent=1))
    if a.out:
        a.out.write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
