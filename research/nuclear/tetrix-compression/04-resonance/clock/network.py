"""All physical coordinates, including the unexcited sectors of each Test 84 clock."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from geometry import words,write,build,H
from clock84 import graph,S
from math import sqrt,pi

def tree(d):
    nodes,_,_,B,_,_=build(d)
    scale=[2**d]+[2**(d-len(p)) for p in nodes for _ in range(3)]
    return nodes,B/np.array(scale)[:,None]

def circuit(d,kind='static',layer=None,distort=0):
    # Nodes keyed by prefix. Local indices follow clock84.py.
    nodes,T=tree(d)
    start={p:15*i for i,p in enumerate(nodes)}
    pos=15*len(nodes)
    root=(pos,pos+1);pos+=2
    arcs=[]
    def bond(a,b,c):
        arcs.extend([(a,b,c),(b,a,c)])
    def corners(p,i):return start[p]+7+i,start[p]+11+i
    def ring(p,k):return start[p]+1+k,start[p]+4+k
    def rate(j):
        if kind=='static': return sqrt(j*(d+1-j))*(1+distort*(j==1))
        if kind=='pulse':return float(layer==j)
        if kind=='bare':return 1.
        raise ValueError(kind)
    inputs=[corners(p,i) for p in words(d-1) for i in range(4)]
    outputs=[root]
    for p in nodes:
        j=d-len(p)
        h=graph(-rate(j)*S.T/2)
        for a,b in zip(*np.nonzero(h)):arcs.append((start[p]+a,start[p]+b,h[a,b]))
        # Add the two same-chamber, equal-weight links to each child port.
        upper=corners(p[:-1],p[-1]) if p else root
        for i in range(4):
            for a,b in zip(corners(p,i),upper):bond(a,b,-rate(j)/2)
        for k in range(3):
            out=ring(p,k)
            if kind=='static':
                for r in range(j+1,d+1):
                    dest=(pos,pos+1); pos+=2
                    for a,b in zip(out,dest):bond(a,b,-rate(r))
                    out=dest
            outputs.append(out)
    i,j,w=zip(*arcs)
    net=coo_matrix((w,(i,j)),shape=(pos,pos)).tocsr()
    net.eliminate_zeros()
    assert (net-net.T).nnz==0
    return net,np.array(inputs),np.array(outputs),T

def place(n,ports,vals):
    x=np.zeros((n,len(ports)),complex)
    x[ports[:,0]]=vals/sqrt(2);x[ports[:,1]]=-vals/sqrt(2)
    return x
def evolve(H,x,t=pi/2):
    return expm_multiply(-1j*t*H,x)
def run(d,kind,distort=0):
    net,source,dest,T=circuit(d,kind,1,distort)
    n=net.shape[0]
    x=place(n,source,np.eye(4**d))
    target=place(n,dest,T)
    if kind=='pulse':
        for j in range(1,d+1):x=evolve(circuit(d,kind,j)[0],x)
    else:x=evolve(net,x)
    assert np.max(abs(x.conj().T@x-np.eye(4**d)))<1e-10
    # In this basis the target vectors are the destination channels.
    amps=(x[dest[:,0]]-x[dest[:,1]])/sqrt(2)@T.T
    assert np.max(abs(amps-np.diag(amps.diagonal())))<1e-10
    power=abs(amps.diagonal())**2
    # Earlier pulses leave earlier detail groups parked. Apply the stated
    # deterministic phase reference to each output before reporting the error.
    phases=np.array([1j**d]+[1j**(d-len(p)) for p in tree(d)[0] for _ in range(3)])
    if kind=='static':phases[:]=1j**d
    err=np.max(abs(x-place(n,dest,T*phases[:,None])))
    if kind!='bare' and not distort:assert err<2.e-11
    # Root mean observes no zero-sum input, including at intermediate times.
    if d==3 and kind=='static' and not distort:
        for t in [.1,.37,.9,1.3]:
            state=evolve(net,place(n,source,np.eye(4**d)),t)
            amp=(state[dest[0,0]]-state[dest[0,1]])/sqrt(2)
            assert max(abs(amp-(1j*np.sin(t))**d/np.sqrt(4**d)))<1e-11
    return dict(depth=d,mode=kind,first_link_shift=distort,sites=n,inputs=4**d,
              common_power=power[0],worst_transfer=min(power),mean_transfer=power.mean(),
              max_complex_error=err)
if __name__=='__main__':
    rows=[]
    for d in range(1,5):
        for k in ['bare','pulse','static']:
            row=run(d,k);rows.append(row);print(row,flush=True)
    for shift in [.01,.05,.1]:
        rows.append(run(3,'static',shift));print(rows[-1],flush=True)
    write('transfer',rows)
