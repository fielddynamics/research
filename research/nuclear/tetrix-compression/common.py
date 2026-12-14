from pathlib import Path
import csv
import numpy as np
from scipy.sparse import coo_matrix
ROOT=Path(__file__).resolve().parent
def save(file,rows):
    with (ROOT/file).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader();w.writerows(rows)
def graph(d):
    # Sierpinski contacts: identical prefix followed by ij..j and ji..i.
    ends=[]
    for suffix in range(d):
        for i in range(4):
            for j in range(i):
                start=np.arange(4**(d-suffix-1))*4**(suffix+1)
                r=(4**suffix-1)//3
                ends.append((start+i*4**suffix+j*r,start+j*4**suffix+i*r))
    a,b=np.hstack(ends)
    G=coo_matrix((np.ones(len(a)),(a,b)),shape=(4**d,)*2).tocsr()
    return G+G.T
def digits(d):
    return np.arange(4**d)[:,None]//4**np.arange(d-1,-1,-1)%4
words=digits(3)
h=(words!=0)@np.array([4,2,1])
layer=7-h
G=graph(3).toarray()
L=np.diag(G.sum(1))-G
low=layer<4
a,b=np.nonzero(np.triu(G))
