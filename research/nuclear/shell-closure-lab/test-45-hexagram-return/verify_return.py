"""Exact Walsh read and mixing lines for the 64 binary hexagram addresses."""
from itertools import product
import json
from pathlib import Path
import sys
import sympy as sp
HERE=Path(__file__).resolve().parent
LAB=HERE.parent
sys.path.insert(0,str(LAB/'test-34-four-gains'))
from verify_gains import save
if not __debug__:
    raise RuntimeError('Run without -O to check identities.')

pairs=list(product(range(8),repeat=2))
def word(x):
    a,b=x
    return tuple(2*((a>>j)&1)+((b>>j)&1) for j in (2,1,0))
words=[word(x) for x in pairs]
assert len(set(words))==64
I=sp.eye(64)
R=I[:,[pairs.index((b,a^b)) for a,b in pairs]]
J=I[:,[pairs.index((b,a)) for a,b in pairs]]
T=(I+R+R.T)/3
W=sp.Matrix([[(-1)**(((a&d).bit_count()+(b&c).bit_count())%2)
              for c,d in pairs] for a,b in pairs])/8
f=sp.Matrix([int(a==0)+int(b==0)+int(a==b) for a,b in pairs])
common=f*f.T/30
Q=sp.diag(*[int(any(x in (0,7) for x in (a,b,a^b))) for a,b in pairs])
P=Q+(I-Q)*(I+J)/2


def projections():
    assert R**3==I and J*R*J==R.T and W*W==I and W.T==W
    assert W*R==R*W and W*J==J*W
    assert f.dot(f)==30 and W*f==R*f==J*f==f
    assert Q.trace()==40 and T.trace()==22 and P.trace()>=40
    out={}
    for name,L,rank,n in [('Q',Q,13,6),('P',P,17,2)]:
        K=L*T-common
        assert K*K==K==K.T and K.trace()==rank
        M=4*(K-K*W*K*W*K)/3
        assert M*M==M==M.T and M.trace()==n and K*M==M
        assert ((I-J)*M/2).trace()==2
        C=(2*K-I)*(2*W*K*W-I)
        assert C**3==I and C*C.T==I
        A=C*K*C.T
        B=C.T*K*C
        ret=K*A*B*K
        assert ret==K-M-M/8
        assert ret.T*ret==K-M+M/64
        assert K*W*K*W*K==K-3*M/4
        out[name]=(K,M)
    return out


def base(i):
    return sp.Matrix([[int(w[:2]==(i,j)) for j in range(4)] for w in words])


def run():
    modes=projections()
    out=[]
    data={}
    for label,(K,M) in modes.items():
        data[label]=dict(rank=int(K.trace()),mixing=int(M.trace()),
                         even_mixing=int(((I+J)*M/2).trace()),odd_mixing=int(((I-J)*M/2).trace()))
        for i in range(4):
            B=base(i)
            D=B.T*K*B
            N=B.T*M*B
            assert (I-J)*T*B*sp.ones(4,1)==sp.zeros(64,1)
            if label=='P':
                if i:
                    j,k=sorted({1,2,3}-{i})
                    v=sp.eye(4)[:,j]-sp.eye(4)[:,k]
                    assert N==v*v.T/3 and (D-N)*v==sp.zeros(4,1)
                else:
                    assert N==sp.zeros(4)
            cols=sp.Matrix.hstack(*D.columnspace())
            x=sp.Symbol('x')
            pol=sp.Poly((cols.T*(x*D-N)*cols).det(),x)
            roots=pol.real_roots()
            assert len(roots)==D.rank()
            top=roots[-1]
            assert (D-N).is_positive_semidefinite and top<=1
            y=sp.ones(4,1)
            out.append(dict(register=label,parent=i,visible=D.rank(),mixed=N.rank(),
                            maximum=str(top),maximum_float=float(top),
                            uniform_parent=str(y.dot(N*y)/y.dot(D*y)),
                            gram=str(D.tolist()),mixing_gram=str(N.tolist())))
    save(HERE/'subspaces.csv',out)
    (HERE/'registers.json').write_text(json.dumps(data,indent=2)+'\n')
    print(data)
    for row in out:
        print(row['register'],row['parent'],row['maximum'],row['uniform_parent'])


if __name__=='__main__':
    run()
