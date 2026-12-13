"""Frozen 4p transfer and the primary nuclear pilot."""
import numpy as np
import csv
from pathlib import Path
import pilot
here=Path(__file__).resolve().parent
rows=list(csv.DictReader((here/'nist_4p.csv').open()))
v=np.array([float(r['IE_eV']) for r in rows if int(r['charge'])==0])
assert v.shape==(6,)
u=np.arange(6)/5
shapes={'linear':u,'half_step':np.array([0,.26034,.52068,.47932,.73966,1.]),
        'copy_mean':np.array([0,.222435,.465273,.424254,.701070,1.])}
# Reconstruct templates independently using only the two training periods.
with (pilot.root/'research/atomic-properties/data/atomic_reference.csv').open() as fp:
    raw={int(r['Z']):float(r['ie_eV']) for r in csv.DictReader(fp)}
normalized=[]
for z in (5,13):
    train=np.array([raw[i] for i in range(z,z+6)])
    normalized.append((train-train[0])/(train[-1]-train[0]))
m=np.mean(normalized,axis=0)
step=np.diff([0,1,2,3,2,1,0])-(1-2*u)
np.testing.assert_allclose(m,shapes['copy_mean'],atol=5.1e-7)
np.testing.assert_allclose(u+step*((m-u)@step)/(step@step),shapes['half_step'],atol=5.1e-6)
print('4p first ionizations in eV, Ge As Se Br. Two target anchors Ga and Kr.')
print('NIST',v[1:-1], 'Se-As',round(v[3]-v[2],6))
for label,shape in shapes.items():
    pred=v[0]+(v[-1]-v[0])*shape
    print(label,np.round(pred[1:-1],6),'MAE',round(np.mean(abs(pred[1:-1]-v[1:-1])),6),
          'Se-As',round(pred[3]-pred[2],6))
pilot.electrons()
pilot.nuclear()
pilot.nuclear(True)
