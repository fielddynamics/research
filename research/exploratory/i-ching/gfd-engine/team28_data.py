"""Check six independent calculations and connect the recorded and propagated responses."""
import json
from pathlib import Path
import sys
import numpy as np
from det28_data import metadata

NAMES=('tree','winding','time','charge','fall','read','history','flux')


def check(d):
    main=metadata()
    one=main['rows'][10]
    tree=d['tree']['rows'][1]
    assert tree['t']==one['t']==1
    assert len(main['pins'])==len(d['charge']['pins'])==21
    assert len(d["charge"]["cosine"])==21 and min(r["minBeta"] for r in d["charge"]["cosine"])>.05
    np.testing.assert_allclose(one['logVolume'],tree['logConditional'],rtol=0,atol=1e-6)
    np.testing.assert_allclose(main['base']['projected']*21,sum(g['power'] for g in tree['grades']),atol=1e-12)
    assert [i for i,p in enumerate(d['charge']['pins']) if p['minBeta']<0]==[14]
    assert d['read']['minimumUnits']==5 and d['read']['hiddenPair']==[9,18]
    for r in d['history']:
        assert abs(r['filtered']-r['link'])<1e-5 and abs(r['free']-r['link'])>60
    for r in d['time']['returns']:
        np.testing.assert_allclose(21*np.log10(r['geometric']),r['logVolume'],atol=1e-8)
    assert d['fall']['large']['cells']==83
    for r in d['flux'].values():
        for key in ('final','mean'):
            a,b=r['aqual'][key][1:]
            assert a*b<0
    assert all(r['cycleUpper']<.153 for r in d['winding']['rows'] if r['winding'] and r['t']==1)


if __name__=='__main__':
    data={}
    for n in NAMES:
        print('Checking',n,flush=True)
        if '--from-runs' in sys.argv:
            work=Path(sys.argv[sys.argv.index('--from-runs')+1])
            data[n]=json.loads((work/(n+'28.json')).read_text())
        else:
            data[n]=__import__(n+'28').metadata()
    check(data)
    head='const TeamData28='
    path=Path('team28_data.js')
    raw=json.dumps(data,separators=(',',':'),allow_nan=False)
    if '--write' in sys.argv:
        path.write_text(head+raw+"\nif(typeof module!=='undefined')module.exports=TeamData28\n")
    else:
        from team24_data import check as compare
        compare(json.loads(raw),json.loads(path.read_text().splitlines()[0][len(head):]))
    print('PASS six studies, time-series determinant and joint checks')
