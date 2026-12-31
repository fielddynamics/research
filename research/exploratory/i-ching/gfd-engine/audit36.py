"""Compare native relabelings, two implementations and the archived exact tables."""
from pathlib import Path
from subprocess import check_output
import json
import sys
import numpy as np
import classical36 as m
from transfer36 import measure


def crosscheck():
    code="""
    const r=require('./register36'),e=r.launch('signed',1)
    const p=Array.from({length:64},(_,i)=>['C','Z','S','E','R'].map(k=>r.map(i,k)))
    console.log(JSON.stringify({gates:r.gates,p,translations:r.translated,links:e.interfaces}))
    """
    ui=json.loads(check_output(['node','-e',code],cwd=m.root))
    assert np.array_equal(np.array(ui['p']).T,[g.argmax(axis=0) for g in [m.C,m.Z,m.S,m.E,m.R]])
    assert [g['q'] for g in ui['gates']]==list(map(list,m.q))
    assert np.array_equal([g['v'] for g in ui['gates']],m.V.T)
    for a,b in zip(m.blocks,[12,4,3,2]):
        assert [i for i,g in enumerate(ui['gates']) if g['block']==b]==a
    # Native group action also permutes neighboring cells. Test all port links.
    t=np.array(ui['translations'])
    ro=np.r_[m.R.argmax(axis=0),64+m.R.argmax(axis=0),128+np.array([2,0,1,5,3,4])]
    def bondset(links):
        return {(a,b,round(w*9)) for a,b,w in links}
    for op,perm in [(t[d],np.arange(4)^d) for d in range(4)]+[(ro,[0,3,1,2])]:
        m.check(m.linear_cell()[np.ix_(op,op)],m.linear_cell())
        assert {tuple(sorted(a)) for a in op[m.pairs]}=={tuple(sorted(a)) for a in m.pairs}
        for i,links in enumerate(ui['links']):
            transformed=[(op[a],134*(1+perm[i])+op[b%134],w) for a,b,w in links]
            assert bondset(transformed)==bondset(ui['links'][perm[i]])
    for j in (1,2,3):
        assert np.array_equal(ro[t[j]],t[[0,3,1,2][j]][ro])
    from transfer36 import triples
    cols=triples()
    assert cols.shape==(3,64,21)
    assert np.array_equal([g['signs'] for g in ui['gates']],cols[:,63,:].T)


if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    result=m.run()
    result['interface']=measure()
    crosscheck()
    path=Path(__file__).with_name('data36')/'exact.json'
    text=json.dumps(result,indent=2)+'\n'
    if '--write' in sys.argv:path.write_text(text)
    assert text==path.read_text()
    print('PASS 64 hexagrams, gate ranks, two-chamber hybrid, native geometry and four exact ports')
