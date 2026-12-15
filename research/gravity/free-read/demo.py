"""Reconstruct a synthetic signal from one complex scalar time series, without shifts."""
import csv
import numpy as np
from ring import ROOT, samples, from_bloch, o


def example():
    # Proof 35's conditional inputs here are amplitudes, not powers.
    baseline = np.full(21, 0.5, dtype=complex)
    first, second = (o.LABELS.index((0,i,1)) for i in (2,3))
    baseline[first] += 0.25j
    change = np.zeros(21)
    change[first], change[second] = 0.25, -0.25
    return baseline+change, baseline-change


def reconstruct(observed, unit=1, dt=np.pi/2):
    """Known complex transfer coefficients and common time and phase references."""
    A = samples(unit, dt, len(observed))
    x, _, rank, _ = np.linalg.lstsq(A, observed, rcond=1e-11)
    if rank < 21:
        raise ValueError('Scalar samples do not separate all 21 components.')
    return x


if __name__ == '__main__':
    a,b = example()
    local = from_bloch(0,np.pi/2,21)
    away = from_bloch(1,np.pi/2,21)
    print('Maximum local difference', max(abs(local@(a-b))))
    print('Maximum neighbor difference', max(abs(away@(a-b))))
    print('Product ratio', np.prod(abs(a)**2)/np.prod(abs(b)**2))
    print('Maximum reconstruction errors', *[max(abs(reconstruct(away@x)-x)) for x in (a,b)])
    with (ROOT/'signals.csv').open('w',newline='') as f:
        out = csv.writer(f,lineterminator='\n')
        out.writerow(['sample','local_a','local_b','neighbor_a','neighbor_b'])
        for n,row in enumerate(zip(local@a,local@b,away@a,away@b),1):
            out.writerow([n,*row])
    with (ROOT/'traces.tex').open('w') as f:
        for j,detector in enumerate((local,away)):
            print(r'\begin{scope}[shift={(0,'+str(-3*j)+')},yscale=5]',file=f)
            print(r'\draw[ink!25] (1,0)--(21,0);',file=f)
            for x,style in ((a,'sea,very thick'),(b,'rust,dashed,thick')):
                coords = ' '.join(f'({i},{v:.8f})' for i,v in enumerate((detector@x).real,1))
                print(r'\draw['+style+'] plot coordinates {'+coords+'};',file=f)
            print(r'\end{scope}',file=f)
            print('Real range',np.real([detector@a,detector@b]).min(),np.real([detector@a,detector@b]).max())
