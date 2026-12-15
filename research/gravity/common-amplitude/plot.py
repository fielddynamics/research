"""Generate the two exact-model illustrations as TeX inputs."""
from pathlib import Path
import numpy as np
import common as a

root = Path(__file__).resolve().parent
with (root/'wave.tex').open('w') as out:
    t = np.linspace(0, 1, 129)
    y = np.array([a.center(k*np.pi)[1].sum()/np.sqrt(21) for k in t])
    for color, data in [('sea',y.real),('rust,dashed',y.imag)]:
        pairs = ' '.join(f'({k:.8f},{v:.9f})' for k,v in zip(t, data))
        print(r'\draw[thick,'+color+r'] plot coordinates {'+pairs+'};', file=out)
print(np.min(y.real),np.max(y.real),np.min(y.imag),np.max(y.imag))
one, four = (a.grade_rows()[i,:] for i in range(2))
for k in (0,1,4,14,16):
    mask = (one+four)*a.C**k
    print(k,[j for j in range(21) if (mask*a.C**j*one.T)[0]==1])
