"""Exact permutations of the 28 Frobenius pairs. All intensities are real shares."""
import sys
from pathlib import Path
import sympy as s
from itertools import permutations
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'frobenius-scale'))
import study as f

pairs=f.PAIRS
lookup={i:j for j,pair in enumerate(pairs) for i in pair}
labels=[tuple(map(f.bits,f.channel(a))) for a,b in pairs]
R=[lookup[(a+9)%63] for a,b in pairs]
F=[lookup[(2*a)%63] for a,b in pairs]
diag={i for i,(a,b) in enumerate(pairs) if a%3==0}
w=s.Matrix([sum(q!=0 for t in pair for q in f.V[t]) for pair in pairs])


def h(mask):
    return [labels.index((d^((d^k)&mask),k^((d^k)&mask))) for d,k in labels]


def shear(ctrl=1,target=2):
    return [labels.index((d^(target if d&ctrl else 0),
                          k^(ctrl if k&target else 0))) for d,k in labels]


def components(*actions):
    unseen=set(range(28))
    orbits=[]
    while unseen:
        orb={min(unseen)}
        while True:
            nxt=orb|{a[i] for i in orb for a in actions}
            if nxt==orb:
                break
            orb=nxt
        orbits.append(orb)
        unseen-=orb
    return sorted(orbits,key=len)


def matrix(perm):
    return s.eye(28)[:,perm]


def average(orbits):
    return s.Matrix(28,28,lambda i,j:sum(s.Rational(1,len(o)) for o in orbits if i in o and j in o))


Q=average(components(R,F))
U=matrix(shear())
T=Q*U*Q
P=s.ones(28)/28


if __name__=='__main__':
    for name,acts in [('L^9',[R]),('plus squaring',[R,F]),('plus all H swaps',[R,F,h(1),h(2),h(4)]),
                      ('L^9 and shear',[R,shear()])]:
        print(name,[len(o) for o in components(*acts)])
    print('Fixed-class points remaining in class after each of six shears:',
          [len({shear(i,j)[a] for a in diag}&diag) for i,j in permutations((1,2,4),2)])
    print('T - P equals -(Q - P)/7:',T-P==-(Q-P)/7)
    print('One unchanged plus seven switched averages:',(Q+7*T)/8==P)
    v=Q*w/sum(w)
    print('Hamming example, total endpoint weight',sum(w))
    for i in range(4):
        print(i,'diagonal share',sum(v[j] for j in diag),'cost',v.dot(v),
              'excess',v.dot(v)-s.Rational(1,28))
        v=T*v
