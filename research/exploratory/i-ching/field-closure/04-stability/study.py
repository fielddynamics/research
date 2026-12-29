import sympy as sp
import numpy as np
q,z=sp.symbols('q z')
H=sp.Matrix([[-1,1,0,0,0,0],[1,-2,1,0,0,0],[0,1,-1,0,0,-1],[0,0,0,0,0,1],[0,0,0,0,1,1],[0,0,-1,1,1,1]])
e=sp.eye(6); v=e[:,2]-e[:,3]; M=v*v.T/2; C=sp.diag(0,0,0,0,1,1); D=e-M-C
E=sp.Matrix.hstack(*[e[:,a]-e[:,3] for a in range(3)],e[:,4],e[:,5])
R=(E.T*E).inv()*E.T
def blocks(eta):
 hm=H+q*((1-eta)*M-eta*C)
 hp=hm+eta*q*(1+q)*D
 return R*hm*E,R*hp*E

def certificate():
    eta=sp.symbols('eta')
    a,b=blocks(eta)
    poly=(-a*b).charpoly(z).as_expr()
    lead=sp.factor(poly.subs(z,q**2*z).expand().coeff(q,10))
    assert sp.simplify(lead-(z+eta**2)**2*(z+(1-eta)**2)*(2*z**2-7*eta*z+4*eta**2)/2)==0
    print("Large q, scaled polynomial:",lead)
    p1=sp.factor(poly.subs({eta:1,q:1}))
    assert sp.expand(p1-z*(z*z+2*z-2)*(z*z+7*z+9))==0
    print("eta=1, r=1/2:",p1)
    gamma=sp.sqrt(sp.sqrt(3)-1)
    beta=(1+sp.sqrt(3))/2
    x=sp.Matrix([1+3*beta,0,-1-2*beta,-beta,-beta,1])
    y=-sp.Matrix([1+3*beta,beta,-1-beta,-3*beta,1,1])/gamma
    hm=H-C
    hp=hm+2*D
    assert sp.simplify(hm*y-gamma*x)==sp.zeros(6,1)
    assert sp.simplify(hp*x+gamma*y)==sp.zeros(6,1)
    assert sp.simplify(x.dot(y))!=0
    # In the full six-coordinate rotating frame the left unstable vector is (y,x).
    pulse=sp.simplify(x[3]/(4*x.dot(y)))
    print("Phase-kick unstable coefficient",pulse,float(pulse))
    print("Asymptotic |cB| slope prefactor",float(abs(pulse)*sp.sqrt(1+1/gamma**2)))
    for val in (sp.Integer(1),sp.S.Half):
        p=poly.subs(eta,val)
        exceptional=sp.Poly(sp.discriminant(p,z)*p.subs(z,0),q)
        roots=[(u,v) for (u,v),m in exceptional.intervals(eps=sp.Rational(1,10**12)) if v>0]
        print('eta',val,'positive roots of discriminant times constant, mapped to r:')
        print(' '.join(f'{float(u/(1+u)):.10f}' for u,v in roots))
        print('r interval                      negative   positive   complex')
        left=sp.S.Zero
        for i in range(len(roots)+1):
            right=roots[i][0] if i<len(roots) else left+2
            mid=(left+right)/2
            sample=sp.Poly(p.subs(q,mid),z)
            neg=sample.count_roots(-sp.oo,0)
            pos=sample.count_roots(0,sp.oo)
            assert (neg==5)==(i==0)
            if i==1:
                assert (neg,pos)==((3,0) if val==1 else (4,1))
            top=float(right/(1+right)) if i<len(roots) else 1.
            print(f'{float(left/(1+left)):11.9f} to {top:11.9f}      {neg}          {pos}          {5-neg-pos}')
            if i<len(roots): left=roots[i][1]
        print('first isolating interval in q:',roots[0])

if __name__=='__main__':
    certificate()
