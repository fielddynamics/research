"""Walsh contrasts in the projective order used in Proof 35. No force constants."""
from itertools import product
import numpy as np
from reference.gfd64.model import grid, chi


def times(a,b):
    z = (a if b&1 else 0) ^ (2*a if b&2 else 0)
    return z^7 if z&4 else z


def readout():
    words = list(product(range(4),repeat=3))
    assert grid == words
    def sign(a,b):
        x=times(a,b)
        return (-1)**(x^times(x,x))
    H = np.array([[sign(i,j) for j in range(4)] for i in range(4)])
    W = np.kron(H,np.kron(H,H))
    subset = np.array([[int((i&j)==j) for j in range(64)] for i in range(64)])
    walsh = (subset * [(-2)**i.bit_count() for i in range(64)]) @ subset.T
    swap = [words.index(tuple((0,2,3,1)[x] for x in v)) for v in words]
    np.testing.assert_array_equal(walsh[swap],W)
    orbit=[]
    a,b,c=1,0,0
    for j in range(63):
        orbit.append((a,b,c))
        a,b,c = times(2,c),a^c,b^c
    assert (a,b,c)==(1,0,0) and set(orbit)==set(words[1:])
    assert all(orbit[(j+21)%63]==tuple(times(2,x) for x in w) for j,w in enumerate(orbit))
    F=np.column_stack([W[:,[words.index(v) for v in orbit[j::21]]].sum(axis=1) for j in range(21)])
    np.testing.assert_array_equal(F.T@F,192*np.eye(21))
    np.testing.assert_array_equal(F@F.T@chi,192*chi)
    grades=np.array([max(i+1 for i,x in enumerate(v) if x) for v in orbit[:21]])
    C=np.roll(np.eye(21,dtype=int),1,axis=0)
    pull=[words.index((y,z,times(2,x)^y^z)) for x,y,z in words]
    np.testing.assert_array_equal(F[pull],F@C)
    assert np.bincount(grades).tolist()==[0,1,4,16]
    return F/np.sqrt(192),C,grades
