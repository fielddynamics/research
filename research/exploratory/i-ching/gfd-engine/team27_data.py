"""Recompute six studies and compare measurements shared between them."""
from pathlib import Path
import json
import sys
import numpy as np
from transmission27_data import metadata

names=('rank','channel','alpha','serial','rotor','source')


def jointly(d,run):
    np.testing.assert_equal(d['alpha']['paper']['alpha'],run['paper'])
    for g,key in zip(d['source']['conditional'],('paperGoal','goal')):
        assert g['strength']==run[key]
    assert d['rank']['forms']['dimensions_with_scalar']==[17,13]
    assert d['serial']['transparentSlopeU']==d['channel']['grade']['involution_trace']==13
    def at(t):
        return next(r for r in run['rows'] if r['t']==t)
    for row in d['serial']['rows']:
        ref=at(row['t'])
        np.testing.assert_allclose(np.log10(row['determinantPower']),ref['logVolume'],atol=1e-8,rtol=0)
        np.testing.assert_allclose(np.log10(row['diagonal']['mean']),ref['logDiagonal'],atol=1e-8,rtol=0)
        assert min(row['routed']['blockedFractions'])>0
    for c in d['channel'].values():
        for row in c['reads']:
            np.testing.assert_allclose(row['signed'],at(row['t'])['signed'],rtol=1e-10)
    for row in d['rotor']['rows']:
        if row['background']=='vacuum' and row['t']>=np.pi/4:
            ref=at(row['t'])
            np.testing.assert_allclose([row['mean'],row['signed_power']],[ref['mean'],ref['signed']],rtol=1e-10)
            np.testing.assert_allclose(row['log10_shape'],ref['logVolume']-21*np.log10(ref['mean']),atol=1e-7,rtol=0)


def compare(x,y):
    if isinstance(x,dict):
        assert x.keys()==y.keys()
        for k in x:
            compare(x[k],y[k])
    elif isinstance(x,list):
        for a,b in zip(x,y,strict=True):
            compare(a,b)
    elif isinstance(x,float):
        np.testing.assert_allclose(x,y,rtol=1e-6,atol=1e-13 if abs(x)>1e-15 else 0)
    else:
        assert x==y


if __name__=='__main__':
    d={}
    for n in names:
        print('Checking',n,flush=True)
        d[n]=__import__(n+'27').metadata()
    jointly(d,metadata())
    head='const TeamData27='
    path=Path('team27_data.js')
    raw=json.dumps(d,separators=(',',':'),allow_nan=False)
    if '--write' in sys.argv:
        path.write_text(head+raw+"\nif(typeof module!=='undefined')module.exports=TeamData27\n")
    else:
        compare(json.loads(raw),json.loads(path.read_text().splitlines()[0][len(head):]))
    print('PASS six studies and shared measurements')
