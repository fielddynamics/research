"""Cross-check Node matrices and nonlinear evolution with a local GFD checkout and SciPy."""
import sys, subprocess, json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
root=Path(sys.argv[1])/'research/gravity'
sys.path.insert(0,str(root/'native-transfer'))
import refine
def run(src):
    return json.loads(subprocess.check_output(['node','-e',"const {Engine}=require('./engine');"+src]))
for mode,n in [('coarse',1),('fine',4)]:
    matrix=np.array(run("const e=new Engine({mode:'"+mode+"'});console.log(JSON.stringify(Array.from(e.x,(_,i)=>Array.from(e.x,(_,j)=>e.weight(i,j)))))"))
    from itertools import combinations
    S=refine.cell.A
    # Match triangles by actual geometry rather than the portable address order.
    source={}
    for p,tri in enumerate(refine.original()):
        for j,t in enumerate(refine.refine(tri,int(n==4))):
            source[tuple(sorted(t))]=p*n+j
    triangles=run("console.log(JSON.stringify(new Engine({mode:'"+mode+"'}).local.nodes.filter(n=>n.tri).map(n=>n.tri)))")
    order=[source[tuple(sorted(tuple(np.asarray(pt)*np.sqrt(n)) for pt in tri))] for tri in triangles]
    if mode=='coarse':
        h=refine.H
        order=[x+1 for x in order]+list(refine.O)
    else:
        h=refine.mesh(1)[0].toarray()
        order+=list(range(128,132))
    assert len(set(order))==len(matrix)
    assert np.array_equal(h[np.ix_(order,order)],matrix)
    print(mode,'matrix matches',matrix.size,'entries')
data=run("const e=new Engine({g:1,omega:1});e.step(2);console.log(JSON.stringify([e.initial,e.snapshot(),e.pairs]))")
initial,final,pairs=data
pairs=np.array(pairs)
def rhs(t,x):
    y=matrix@x
    for i in (0,64):
        w=x[i:i+64]
        y[i:i+64]+=2*w-np.repeat(w.reshape(4,16).mean(1),16)-np.repeat(w.reshape(16,4).mean(1),4)
    r=np.sqrt((abs(x[pairs])**2).mean(1))
    y[pairs]+=x[pairs]*(r/(1-r))[:,None]
    return -1j*y
z=lambda v:np.array(v['x'])+1j*np.array(v['y'])
sol=solve_ivp(rhs,[0,2],z(initial),rtol=1e-12,atol=1e-14,method='DOP853')
err=max(abs(sol.y[:,-1]-z(final)))
print('nonlinear maximum error vs DOP853',err)
assert sol.success and err<1e-10
