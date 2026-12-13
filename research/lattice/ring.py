"""The reindexed alternating tensor is a grade-two skew operator."""
from lattice import *
ring=[(1,0,0),(1,1,0),(0,1,0),(0,1,1),(0,0,1),(1,0,1)]
cube=ring+[(0,0,0),(1,1,1)]
X=s.Matrix([[1-2*u for u in a] for a in cube])
D=s.diag(*map(parity,cube))
N=s.Matrix([[0,-1,1],[1,0,-1],[-1,1,0]])
K=s.Matrix([[signed(tuple(2*u+v for u,v in zip(a,b))) for b in cube] for a in cube])
def verify():
    assert K==-K.T and K==D*X*N*X.T*D/8
    assert X.T*X==8*s.eye(3) and X.T*D*X==s.zeros(3)
    assert K*X==s.zeros(8,3) and D*K*D*X==X*N
    assert K*s.ones(8,1)==K*D*s.ones(8,1)==s.zeros(8,1)
    assert K.rank()==2 and K**3==-3*K
    assert K.eigenvals()=={0:6,s.sqrt(3)*s.I:1,-s.sqrt(3)*s.I:1}
    assert K[:3,:]==K[3:6,:] and K[6:,:]==s.zeros(2,8)
    assert K[:6,:6]==s.Matrix(6,6,lambda a,b:s.sin(2*s.pi*(b-a)/3)/s.sqrt(3))
    for m in range(6):
        v=s.Matrix([s.cos(m*s.pi*j/3)+s.I*s.sin(m*s.pi*j/3) for j in range(6)]+[0,0])
        ev={2:s.sqrt(3)*s.I,4:-s.sqrt(3)*s.I}.get(m,0)
        assert (K*v-ev*v).expand()==s.zeros(8,1)
    assert N**2==s.ones(3)-3*s.eye(3)
    print('All exact ring and Walsh checks passed.')
    print('2K in cyclic order followed by the two axial vertices:')
    for row in (2*K).tolist():print(*row)
    print('Rank',K.rank(),'eigenvalues',K.eigenvals())
if __name__=='__main__':verify()
