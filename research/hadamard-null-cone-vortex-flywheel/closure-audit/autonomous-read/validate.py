"""Fresh binary inventories and a different integration method for the receiver."""
import json
import numpy as np
from scipy.integrate import solve_ivp

import closure as c


def validate():
    rng = np.random.default_rng(49513)
    h = 0.001
    rows = []
    for count in range(1,65):
        for _ in range(4):
            occupied = rng.choice(64,size=count,replace=False)
            record = c.LEDGER[:,occupied].sum(axis=1)
            # The receiver gets only three complex snapshots of the local chamber
            # and centre. It has no access to RK45 derivatives or to TetB.
            trace = solve_ivp(lambda t,x: c.model.rhs(x), (0,2*h),
                              c.prepare(record), t_eval=[0,h,2*h], method='RK45',
                              rtol=1e-12, atol=1e-14)
            if not trace.success:
                raise RuntimeError(trace.message)
            local = trace.y[c.LOCAL].T
            noise = rng.normal(size=local.shape)+1j*rng.normal(size=local.shape)
            def err(estimate):
                return float(np.max(np.abs(estimate-record)))
            rows.append([err(c.from_local_positions(local,h)),
                         err(c.correct_three(local,h)),
                         err(c.correct_three(local+1e-8*noise,h)),
                         err(c.correct_three(local+1e-7*noise,h))])
    names = ['raw','corrected','noise_1e-08','noise_1e-07']
    return {key:dict(trials=len(col),below_half=int((col<0.5).sum()),
                     worst=float(col.max()),median=float(np.median(col)))
            for key,col in zip(names,np.array(rows).T)}


if __name__ == '__main__':
    text = json.dumps(validate(),indent=2)
    print(text)
    (c.HERE/'validation.json').write_text(text+'\n')
