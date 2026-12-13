"""Transport the full unipotent blocks to the vortex-compatible contrast space."""
import numpy as np
from core import H4, R, kron


def embedding(anchor=3):
    # Last nonzero frequency = anchor. Earlier base-four digits are free.
    if anchor not in (1,2,3):
        raise ValueError('The anchor must belong to the three-cycle')
    H=kron(H4,H4,H4)
    columns=[(4**(2-j))*(4*x+anchor) for j in range(3) for x in range(4**j)]
    return (np.eye(64,dtype=int)+R+R.T)@H[:,columns]


def blocks(s=1, t=1):
    a=np.array([[1,0],[t,1]])
    S=kron(a,a)
    out=np.zeros((21,21),dtype=np.result_type(S,s))
    out[0,0]=1
    out[1:5,1:5]=s*S
    out[5:,5:]=kron(S,S)
    return out


def transported(s=1,t=1,anchor=3):
    Z=embedding(anchor)
    return Z@blocks(s,t)@Z.T/192
