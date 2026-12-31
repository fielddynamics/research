"""Recompute the waist current and export the samples for Figures 3.4–3.6.
Run with Python and NumPy. The site order is +x, -z, +y, -x, +z, -y.
"""
from pathlib import Path
import csv
import numpy as np

here = Path(__file__).resolve().parent
with np.load(here / "highres.npz") as record:
    q, t, rates = (record[key] for key in ("q", "time", "rates"))
    expected = record["full"]

# For H_ij = -1/2 the outward current is Im(conj(q_i)*q_j).
p = q.conj() * np.roll(q, -1, axis=1)
s = q.conj() * np.roll(q, -2, axis=1)
j = p.imag
currents = np.column_stack((j, s.imag))
moment = currents.sum(axis=1) / np.sqrt(3)
spec = abs(np.fft.fft(q, axis=1))**2 / 6
np.testing.assert_allclose(moment, spec[:, 1] - spec[:, 5], atol=1e-13)
loops = np.column_stack([np.angle(z).sum(axis=1)/(2*np.pi)
                         for z in (p, s[:, ::2], s[:, 1::2])])
active = np.min(abs(q)**2, axis=1) > 1e-7
def passes(direction):
    return (active & (np.abs(loops-direction).max(axis=1) < 1e-8)
            & ((direction * currents).min(axis=1) > 1e-9))
full = passes(1) | passes(-1)
np.testing.assert_array_equal(full, expected)
# Even sites form the upper triangle. A forward step from an odd site rises.
up = j[:, 1::2].sum(axis=1)
down = j[:, ::2].sum(axis=1)
waist = up - down
rows = np.flatnonzero(full)
assert len(rows) == 45 and np.all(passes(1)[rows])
assert np.all(waist[rows[:28]] > 0) and np.all(waist[rows[28:]] < 0)
assert np.all(rates[rows, 0] > 0) and np.all(rates[rows, 1] < 0)
columns = ['t', 'moment', 'w_ring', 'w_upper', 'w_lower',
           'up', 'down', 'waist_up', 'A_into_core', 'core_into_B', 'dP_core_dt']
columns += [f'J_{i}_to_{(i+step)%6}' for step in (1, 2) for i in range(6)]
with (here/'waist.csv').open('w', newline='') as out:
    writer = csv.writer(out)
    writer.writerow(columns)
    for i in rows:
        row = [t[i], moment[i], *np.rint(loops[i]).astype(int), up[i], down[i],
               waist[i], rates[i,0], -rates[i,1], rates[i].sum(), *currents[i]]
        writer.writerow(row)
        if t[i] in (53.05, 76.18):
            print(dict(zip(columns[:11], row)))
print("Saved", len(rows), "samples from", len(t), "times")
