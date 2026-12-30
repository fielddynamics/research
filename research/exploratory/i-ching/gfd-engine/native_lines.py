"""Paired-line hopping and the obstruction for one-port signed transfers."""
from collections import Counter
from itertools import permutations, product
from pathlib import Path
import json
import subprocess

import numpy as np
import sympy as sp

from reference.gfd64.model import full, f, c, u, k, T, parity
from octal_traffic import table, plus, word

C = table(plus)
target = sp.Matrix([0,4,0,0,-2,-1,-1,0])
R = sp.Matrix([[-1,1,0,0,1,-1,0,0],[0,0,-1,1,0,0,1,-1]])

def hops():
    h = full()
    labels = list(zip(c,u,k))
    lookup = {tuple(t):i for i,t in enumerate(labels)}
    assert np.array_equal(np.diag(h)[:64], 1+2*(c==k))
    assert np.array_equal(h[:64,:64],h[64:128,64:128])
    for side in [0,64]:
        changes = Counter()
        for i,j in zip(*np.nonzero(h[:64,side:side+64])):
            if side==0 and i>=j:
                continue
            changes[''.join(a for a,x,y in zip('cuk',labels[i],labels[j]) if x!=y)]+=1
        assert changes==({'uk':48,'cu':24,'k':24} if not side else {'k':48,'cuk':48})
        print('Cross-chamber' if side else 'Within chamber',dict(changes))
    weights = sp.Matrix([sum(int(h[i,i]) for i in [lookup[word(a,plus(a,d))] for a in range(8)])
                         for d in range(8)])
    assert list(weights)==[16,10,12,14,8,14,12,10]
    assert list(R*weights)==[-12,4]
    print('On-site weights',list(weights),'outer differences',list(R*weights))

def live():
    js="""
    const {Engine}=require('./engine')
    const rows=[]
    for(const port of [0,1,2,3])for(const routing of ['resolved','uniform']){
      for(const omega of [0,1]){
        const e=new Engine({seed:'transfer',count:2,interface:routing,port,omega,g:omega})
        const {ptr,j,v}=e.H
        const edges=[]
        for(let i=0;i<e.length;i++)for(let l=ptr[i];l<ptr[i+1];l++)edges.push([i,j[l],v[l]])
        const start=Array.from(e.x)
        e.step(.7)
        rows.push({port,edges,start,pairs:e.pairs,x:Array.from(e.x),y:Array.from(e.y)})
      }
    }
    console.log(JSON.stringify(rows))
    """
    return json.loads(subprocess.check_output(['node','-e',js],cwd=Path(__file__).parent))

def covariance(row):
    a,b,w=np.array(row['edges']).T
    h=np.zeros((264,264),int)
    assert np.max(abs(w*144-np.rint(w*144)))<1e-11
    h[a.astype(int),b.astype(int)]=np.rint(w*144)
    pairs={frozenset(x) for x in row['pairs']}
    state=np.array(row['x'])+1j*np.array(row['y'])
    for p in permutations(range(4)):
        if p[row['port']]!=row['port']:
            continue
        orientation=parity(p)
        rotation=T[list(p)].T@T//4
        mapping=np.array(p)
        tile=16*mapping[f]+4*mapping[c]+mapping[u]
        local=np.r_[tile,64+tile,128,129+np.argmax(abs(rotation),axis=0)]
        sign=np.r_[np.ones(129,int),rotation.sum(axis=0)]
        order=np.r_[local,132+local]
        sign=np.tile(sign,2)
        assert len(set(order))==264 and np.all(abs(sign)==1)
        assert np.array_equal(h[np.ix_(order,order)],h*np.outer(sign,sign))
        assert {frozenset(order[i] for i in pair) for pair in pairs}==pairs
        assert np.array_equal(np.array(row['start'])[order],orientation*sign*row['start'])
        assert np.max(abs(state[order]-orientation*sign*state))<1e-12

def restriction(port):
    # Words missing two of the three unmarked labels admit an odd stabilizer.
    group=[p for p in permutations(range(4)) if p[port]==port]
    def canon(w):
        return min(tuple(p[j] for j in w) for p in group)
    reps=sorted({canon(w) for w in product(range(4),repeat=3) if len(set(w)-{port})>=2})
    assert len(reps)==7
    M=sp.Matrix([[sum(canon(word(a,plus(a,d)))==rep for a in range(8))
                  for rep in reps] for d in range(8)])
    W=C*M
    assert R[1,:]*M==W[3,:]
    if port in (0,3):
        assert M==M[[0,7,6,5,4,3,2,1],:]
        assert W.rank()==2 and W.row_join(target).rank()==3
        print('Port',port,'reversal-even, output rank 2')
    else:
        left = sp.Matrix([0,-3,-2,-3,-6,-5,0,0] if port==1 else [0,1,-2,-3,-2,-1,0,0])
        assert M.rank()==7 and W.rank()==5
        assert left.T*W==2*R[0,:]*M
        assert left.dot(target)==(5 if port==1 else 9)
        print('Port',port,'output rank 5, obstruction',left.dot(target),'/ 2')

if __name__=='__main__':
    hops()
    for port in range(4):
        restriction(port)
    rows=live()
    assert len(rows)==16
    for row in rows:
        covariance(row)
    print('PASS 16 live pair configurations, 96 symmetry checks')
