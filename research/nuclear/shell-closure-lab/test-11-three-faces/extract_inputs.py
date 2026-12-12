"""Optional provenance check from the repository and the AME2020 fixed-width file."""
import csv
import hashlib
import json
from pathlib import Path
import sys
import numpy as np

LAB=Path(__file__).resolve().parents[1]
RESEARCH=LAB.parents[1]
CLOSURE=RESEARCH/"hadamard-null-cone-vortex-flywheel"/"closure-audit"
BASE=RESEARCH/"isobar-contrast"
sys.path[:0]=[str(CLOSURE),str(BASE)]
import stage_vii as sev
from verify_arm_resonance import stage_ix


def extract():
    _,nine=stage_ix()
    # Stage VII reindexed by the outer tile's missing corner and the opposite inner label.
    ix=[sev.outer[s,i,j] if i!=j else sev.inner[1-s,j]
        for s in (0,1) for j in range(4) for i in range(4)]+[sev.O]
    assert sorted(ix)==list(range(33))
    data=dict(stage_vii_permutation=ix,
              sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [
              CLOSURE/"stage_vii.py",BASE/"verify_arm_resonance.py",BASE/"verify_unfolded_fill.py"]})
    for name,h in [('IX',nine),('H0',sev.H0[np.ix_(ix,ix)]),('V',sev.V[np.ix_(ix,ix)])]:
        assert np.array_equal(h,h.T)
        data[name]=[[int(i),int(j),float(h[i,j])] for i,j in zip(*np.nonzero(np.triu(h)))]
    (LAB/"data"/"cell-operators.json").write_text(json.dumps(data,separators=(',',':'))+'\n')


def errors(path):
    raw=path.read_bytes()
    assert hashlib.sha256(raw).hexdigest()=="e8599c6d7f724fac91934e59f1b9de8fb8f63e820f4b39456b790665ed2a3307"
    with (LAB/"data"/"ame2020_mass_excess.csv").open() as fp:
        masses={(int(r['Z']),int(r['N'])):float(r['mass_excess_keV']) for r in csv.DictReader(fp)}
    with (LAB/"data"/"ame2020-sigma.csv").open("w",newline="") as fp:
        w=csv.writer(fp,lineterminator="\n")
        w.writerow(["Z","N","sigma_keV"])
        for row in raw.decode("latin1").splitlines()[36:]:
            if not row.strip() or '#' in row[28:42]:
                continue
            k=(int(row[9:14]),int(row[4:9]))
            assert masses.pop(k)==float(row[28:42])
            w.writerow([*k,row[42:54].strip()])
    assert not masses


if __name__=="__main__":
    extract()
    if len(sys.argv)>1:
        errors(Path(sys.argv[1]))
