import numpy as np
from classical36 import R, E, Y, bulk, q, pairs, linear_cell, block_diag, G, T
from reference.gfd64.model import chi
from scipy.linalg import eigvals, null_space
H=linear_cell()
n=len(H)
I=np.eye(n)
rot=block_diag(R,R,np.eye(6)[:,[2,0,1,5,3,4]])
mirror=block_diag(E,E,np.eye(6)[:,[1,0,2,4,3,5]])
zeta=np.exp(2j*np.pi/3)
P=(I+zeta.conjugate()*rot+zeta*rot.T)/3
M=(P+P.conj()).real
print('mirror',np.linalg.norm(mirror@H-H@mirror))
shell=np.r_[chi,chi,np.zeros(6)]
mask=np.diag(shell**2)
unit=I[pairs]*shell[pairs][:,:,None]
W=unit.sum(axis=1)/np.sqrt(2)
proj=W.T@W
Q=np.linalg.eigh(M)[1][:,-88:]
A=np.linalg.eigh(M@((I+mirror)/2))[1][:,-44:]
D=np.linalg.eigh(M@((I-mirror)/2))[1][:,-44:]
def bdg(s,r,b=A):
    minus=b.T@(H-(3-2*s)*I+r/(1-r)*(mask-I))@b
    plus=minus+r/(1-r)**2*(b.T@proj@b)
    return np.block([[0*minus,minus],[-plus,0*minus]])
if __name__=='__main__':
    w=np.linalg.eigh(mask@M)[1][:,-32:]
    z=null_space((I-mask)@H@w)
    print('shell',z.shape)
    print('pair',shell[pairs[:6]])
    for s in [1,-1]:
        print('s',s)
        for r in [.0001,.001,.01,.05,.1,.108253,.2,.3,.4,.5,.6,.7,.8,.9]:
            ev=eigvals(bdg(s,r))
            print(r,ev[ev.real.argmax()],(ev.real>1e-7).sum(),eigvals(bdg(s,r,D)).real.max())
