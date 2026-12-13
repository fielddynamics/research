"""Audit archived radial sweeps without loading the PySCF dependency."""
import csv
from pathlib import Path
from scipy.constants import physical_constants
import numpy as np
here=Path(__file__).resolve().parent
def read(name):
    with (here/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))
def gaps(name):
    q={}
    for r in read(name):
        q.setdefault(r['symbol'],[]).append(float(r['E_hartree']))
    return {a:(np.array(v)-v[0])*physical_constants['Hartree energy in eV'][0] for a,v in q.items()}
a,b,c=map(gaps,['nonrel','pbe','fine'])
assert a.keys()==b.keys()==c.keys()
print('Energy relative to Madelung, eV. Candidates in repository order.')
for tag in ['Cr','Mo','W','Ni','Pd','Pt']:
    print(tag,'nonrel',np.round(a[tag],4),'scalar relativistic',np.round(c[tag],4))
assert all(np.argmin(b[k])==np.argmin(c[k]) for k in b)
print('Largest grid shift in relative energies',max(max(abs(b[k]-c[k])) for k in b))
print('Rows with changed minimum under relativity',*[k for k in b if np.argmin(a[k])!=np.argmin(b[k])])
ions=read('ions')
with (here.parent/'test-87-shell-occupancy/nist_4p.csv').open() as fp:
    data={(r['Z'],r['charge']):float(r['IE_eV']) for r in csv.DictReader(fp)}
assert len(ions)==len(data)==21
for r in ions:
    np.testing.assert_allclose(float(r['model_eV'])-data[r['Z'],r['charge']],float(r['error_eV']))
for name,group in [('all',ions),('neutral',[r for r in ions if int(r['charge'])==0]),
         ('interior neutral',[r for r in ions if int(r['charge'])==0 and 31<int(r['Z'])<36]),
         ('ions',[r for r in ions if int(r['charge'])>0])]:
    print(name,len(group),'ionization MAE %.6f eV'%np.mean([abs(float(r['error_eV'])) for r in group]))
