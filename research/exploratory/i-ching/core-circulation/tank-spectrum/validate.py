"""Run from this folder after history.py. Verifies rotating sector degeneracies and trajectory measurements."""
from spectrum import *
from itertools import groupby
from pathlib import Path
def counts(x):
    z=x['time']
    eps=1e-8
    turn=(x['minJ']>eps)|(x['maxJ']<-eps)
    F=np.array([x[k] for k in ('waist','Ain','Bout')])
    fw=turn&(F.min(axis=0)>eps)
    bw=turn&(F.max(axis=0)<-eps)
    print(len(z)-1,'samples excluding t0','turn',sum(turn),'fw',sum(fw),'bw',sum(bw),'longest',z[1]*max(len(list(g)) for value,g in groupby(fw|bw) if value))
    return np.array([fw,bw])
f=np.genfromtxt('r565_0.01.csv',delimiter=',',names=True)
c=np.genfromtxt('r565_0.02.csv',delimiter=',',names=True)
assert np.array_equal(counts(f)[:,::2],counts(c))
for k in ('time','waist','Ain','Bout','core_even','core_odd','minJ','maxJ'):
    print(k,'max shared-time drift',np.max(abs(c[k]-f[k][::2])))
for k in range(6):
    ok=(f['time']>k*20)&(f['time']<=(k+1)*20)
    print('window',20*k,20*(k+1),'mean waist',np.mean(f['waist'][ok]),'peak',np.max(abs(f['waist'][ok])))
for parity in [1,-1]:
    b=basis(parity)
    anti=np.linalg.eigh(M@(I+parity*swap)/2@(I-mirror)/2)[1][:,-22:]
    assert np.linalg.norm(M@(I+parity*swap)/2-b@b.T-anti@anti.T)<1e-10
    assert np.allclose(rot@M,M@rot)
    assert np.allclose(swap@H,H@swap)
    assert np.allclose(swap@proj,proj@swap)
    assert np.allclose(mirror@proj,proj@mirror)
    assert np.allclose(rot@proj,proj@rot)
    # Reflection and C3 imply mirror degeneracy. Check growth roots in both subspaces.
    first=np.array(sorted(roots(1,.565,b)))
    second=np.array(sorted(roots(1,.565,anti)))
    print('parity',parity,'growth, angular frequency, core fraction',first)
    np.testing.assert_allclose(first,second,atol=1e-9)
with open('scan.csv','w') as fh:
    fh.write('shell_sign,load,parity,growth,frequency,core_fraction\n')
    for s in [1,-1]:
        bs=[basis(i) for i in (1,-1)]
        for r in np.arange(1,200)/200:
            for parity,b in zip([1,-1],bs):
                for g,w,h in roots(s,r,b):
                    fh.write(f'{s},{r},{parity},{g},{w},{h}\n')
