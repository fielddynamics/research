"""Generate the numerical comparison and independent controls."""
import json
import csv
import numpy as np
import closure as c


def error(x, y):
    return float(np.max(np.abs(x-y)))


def run():
    rng = np.random.default_rng(2701)
    step = 0.0005
    times = np.arange(17)*step
    rows = []
    for name, b in c.cases():
        record = c.LEDGER@b
        state = c.prepare(record)
        exact = c.decode(*c.analytic_read(state))
        trajectory = c.evolve(state, times)
        check = c.evolve(state, times, rtol=1e-13)
        norm = np.sum(np.abs(trajectory)**2, axis=1)
        energy = np.array([c.model.energy(p) for p in trajectory])
        output = np.array([c.observe(p[c.LOCAL],c.model.rhs(p)[c.A])
                           for p in trajectory])
        for stride in [4,2,1]:
            h = step*stride
            samples = trajectory[::stride,c.LOCAL][:5]
            y = output[::stride][:3]
            d = c.decode(y[0], c.slope3(y,h))
            three = c.from_local_positions(samples[:3],h)
            corrected = c.correct_three(samples[:3],h)
            five = c.from_five_positions(samples,h)
            refined = c.from_five_positions(check[::stride,c.LOCAL][:5],h)
            row = dict(case=name, step=h, exact=error(exact,record),
                       response3=error(d,record), local3=error(three,record),
                       local3_corrected=error(corrected,record),
                       local5=error(five,record), tolerance_change=error(five,refined),
                       norm_drift=error(norm,norm[0])/norm[0],
                       energy_drift=error(energy,energy[0])/max(1,abs(energy[0])))
            # One seeded synthetic draw per record/step. Independent real and
            # imaginary noise with absolute standard deviation sigma each.
            noise = rng.normal(size=samples.shape)+1j*rng.normal(size=samples.shape)
            row["noise_corrected_1e-08"] = error(
                c.correct_three((samples+1e-8*noise)[:3], h),record)
            for sigma in [1e-10,1e-8,1e-6]:
                noisy = c.from_five_positions(samples+sigma*noise,h)
                row[f'noise_{sigma:g}'] = error(noisy,record)
            rows.append(row)
    return rows


def summarize(rows):
    summary = {}
    for step in sorted({r['step'] for r in rows}):
        group = [r for r in rows if r['step']==step]
        table = {}
        for key in list(group[0])[2:]:
            values = np.array([r[key] for r in group])
            table[key] = dict(max=float(values.max()),median=float(np.median(values)))
            if key.startswith(('local','response','noise')):
                table[key]['below_half'] = int((values < 0.5).sum())
        summary[str(step)] = table
    return summary


if __name__ == '__main__':
    rows = run()
    report = summarize(rows)
    with (c.HERE/'errors.csv').open('w',newline='') as file:
        writer = csv.DictWriter(file, fieldnames=rows[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    (c.HERE/'results.json').write_text(json.dumps(report, indent=2)+'\n')
    for h, group in report.items():
        print(h, {k: (round(v['max'],6), v.get('below_half')) for k,v in group.items()})
