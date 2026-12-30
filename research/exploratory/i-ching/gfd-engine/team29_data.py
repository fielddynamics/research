"""Reproduce six independent closure tests, then compare overlapping observations."""
import json
import sys
from pathlib import Path
import numpy as np
from closure29_data import metadata

names=('dual','read','settle','register','clock','work')


def audit(d):
    core=metadata()
    m=d['dual']['mixtures'][0]
    visible=d['clock']['trials']['visible']
    assert m['power']==d['clock']['power']==d['work']['power']
    np.testing.assert_allclose([m['normalized'],m['muEven']],[core['scans'][1]['speed'],visible['omega']])
    np.testing.assert_allclose(visible['rayPeriod']*m['normalized'],np.pi)
    for a,k in zip(core['pair'],['samePowerCut','samePowerJoined','settled']):
        b=d['settle'][k]
        np.testing.assert_allclose([a['mu'],a['q'],a['speed']*np.sqrt(a['q'])],
                                   [b['mu'],b['power'],b['residual']],atol=1e-12)
    assert d['read']['singerAndOrigin']['rank']==2*d['register']['full']['rank']+4
    assert d['clock']['projectedNorm2'][-1]==0 and d['read']['singerAndOrigin']['fullResidual2'][1]>0
    assert d['register']['maxResidual']<1e-11 and d['register']['duplicate']['rank']==20
    assert np.prod([r['forceOverMass'] for r in d['work']['rows']])<0


if __name__=='__main__':
    d={}
    for n in names:
        print('Checking',n,flush=True)
        if '--from-runs' in sys.argv:
            root=Path(sys.argv[sys.argv.index('--from-runs')+1])
            d[n]=json.loads((root/(n+'29.json')).read_text())
        else:
            d[n]=__import__(n+'29').metadata()
    audit(d)
    path=Path('team29_data.js')
    header='const TeamData29='
    raw=json.dumps(d,separators=(',',':'),allow_nan=False)
    if '--write' in sys.argv:
        path.write_text(header+raw+"\nif(typeof module!=='undefined')module.exports=TeamData29\n")
    else:
        from team24_data import check
        check(json.loads(raw),json.loads(path.read_text().splitlines()[0][len(header):]))
    print('PASS six studies and cross-checks')
