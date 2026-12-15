"""Study 18. Integer numerators for the Tetrix, torsion and the native cell."""
from itertools import combinations, permutations, product
import csv
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent/'paired-core'))
sys.path.insert(0, str(ROOT.parent/'trigram-routes'))
import native_cell as cell
import routes as r

DIGITS = range(4)
WORDS = tuple(product(DIGITS, repeat=3))
INNER = tuple(w for w in WORDS if len(set(w))==3)
BASIS = tuple((i,j,k) for i in DIGITS for j,k in combinations(DIGITS,2))
I = np.eye(64,dtype=int)
E = I[:,[WORDS.index(w) for w in INNER]]
J24 = E.T@E


def perm(labels, action):
    return np.eye(len(labels),dtype=int)[:,[labels.index(action(w)) for w in labels]]


def relabel(p,w):
    return tuple(p[i] for i in w)


def contact(w):
    a,b,c = w
    return (a,b,6-a-b-c) if len(set(w))==3 else w


def rotation(w):
    return relabel((0,3,1,2),w)


def rep(w):
    return min(w,rotation(w),rotation(rotation(w)))


def tensor(i,j,k):
    # Coordinate of e_i tensor (e_j wedge e_k), unit weight in the wedge basis.
    return (1 if j<k else -1)*J24[:,BASIS.index((i,min(j,k),max(j,k)))]


def tensor_action(p):
    return np.column_stack([tensor(p[i],p[j],p[k]) for i,j,k in BASIS])


def torsion_map(time):
    signs = [1 if a==time else -1 for a in DIGITS]
    return np.diag([signs[i]*signs[j]*signs[k] for i,j,k in BASIS])


# M/sqrt(2) is the normalized orbit map of the torsion regular-representation seed.
M = np.column_stack([tensor(i,i,j)+tensor(i,k,6-i-j-k) for i,j,k in INNER])
# U/sqrt(2) embeds the wedge coefficients into the full three-index tensor.
U = np.column_stack([I[:,WORDS.index((i,j,k))]-I[:,WORDS.index((i,k,j))] for i,j,k in BASIS])
R = perm(WORDS,rotation)
J = perm(WORDS,lambda w:relabel((0,2,1,3),w))
B = perm(WORDS,contact)
P = B @ np.diag([1 if w not in INNER or w[1]==0 else -1 for w in WORDS])
Z = I+R+R@R
# Change the six-bit order from Study 17 to paired digits 2a_j+b_j.
def address(w):
    return sum((q//2*8+q%2)*(4>>i) for i,q in enumerate(w))


ORDER = [address(w) for w in WORDS]
W = r.W8[np.ix_(ORDER,ORDER)]  # divide by 8
GATES = [s[np.ix_(ORDER,ORDER)] for s in r.S]
K = E.T@W@E
SUB = (J24+E.T@(R+R@R)@E)
H = cell.H
PORT = cell.C[:4]   # unnormalized active ports
A_TILES = np.arange(1,17)    # original face ownership, not the port label
B_TILES = np.arange(17,33)
BASE = cell.base
LATERAL = np.array([i for i in B_TILES if i not in BASE])


def load(first=0,second=1):
    """Chosen interface to B laterals. Discard equal labels and sum the free digit."""
    L = np.zeros((36,64),dtype=int)
    for col,w in enumerate(WORDS):
        a,b = w[first],w[second]
        if a!=b:
            side = [j for j in DIGITS if j!=a].index(b)
            L[:,col] = cell.F[4+a][:,side]
    return L


L = load()
REPS = sorted({rep(w) for w in INNER})


def orbit(name):
    return np.array([int(rep(w)==tuple(map(int,name))) for w in WORDS])


a120,a130,a123,a132 = map(orbit,['120','130','123','132'])
X = a120+a130-a123-a132
Y = a120-a130+a123-a132
ODD = Z@(I-J)
EVEN = Z@(I+J)


def label(w):
    return ''.join(map(str,w))


def save():
    print('All 24 addresses, 12 contacts, 24 wedge coordinates')
    print('Contact sum/difference in the wedge basis',np.array_equal(M.T@M,2*J24))
    print('Trace of compressed read',np.trace(K)//8,'and wedge read',np.trace(U.T@W@U)//16)
    with (ROOT/'contacts.csv').open('w',newline='') as f:
        table = csv.writer(f,lineterminator='\n')
        table.writerow(['cell','partner','incident_sum','nonincident_difference','parity_swap_sign'])
        for a,b,c in INNER:
            d = 6-a-b-c
            if c<d:
                table.writerow([label((a,b,c)),label((a,b,d)),label((a,a,b)),label((a,c,d)),
                                1 if b==0 else -1])
    for name,gate in [('contact',B),('exchange',J),('frame parity',P)]:
        print(name,'positive rotation triples',np.trace(E.T@Z@(I+gate)@E)//6,
              'negative',np.trace(E.T@Z@(I-gate)@E)//6)
    with (ROOT/'responses.csv').open('w',newline='') as f:
        table = csv.writer(f,lineterminator='\n')
        table.writerow(['probe','read','first_digit','second_digit','input_norm2','A_leading_power',
                        'port_H_0','port_H_1','port_H_2','port_H_3','scalar_H2'])
        probes = [('X',X),('Y',Y)]+[(label(w),orbit(label(w))) for w in REPS]
        for name,v in probes:
            for mode,read in [('direct',8*I),('Walsh',W)]:
                for a,b in permutations(range(3),2):
                    z = load(a,b)@read@v
                    m = H@z
                    out = [z@z/64,m[A_TILES]@m[A_TILES]/64,*(PORT@m/8), (H@m)[0]/8]
                    table.writerow([name,mode,a+1,b+1,*out])
                    if a==0 and b==1 and (name in ('X','Y') or mode=='direct'):
                        print(name,mode,*(f'{x:g}' for x in out))


if __name__=='__main__':
    save()
