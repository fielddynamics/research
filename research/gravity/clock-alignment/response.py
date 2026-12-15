"""Coherent response with the intensity masks of Proof 35. Coefficients to e^2."""
import csv
from pathlib import Path
import sympy as s
import clock as c


def middle():
    X=c.compress()
    return X.T*s.diag(*[int(b!=0 and d==0) for a,b,d in c.p.TRIPLES])*X/3


def response(r, weight, transmission=None, initial=None, count=21):
    """Return F(0), (log F)' and (log F)'' for real data (normalize by input power)."""
    C,B,D=c.reduced()
    I=s.eye(21)
    Y=I-weight*middle()
    A=C*(I+(r-1)*D)*(I+(r-1)*B)
    if transmission is not None:
        A=A*transmission
    x=initial if initial is not None else s.ones(21,1)
    norm=x.dot(x)
    a=b=s.zeros(21,1)
    for _ in range(count):
        x,a,b=A*x, A*(a+Y*x/2), A*(b+Y*a/2-Y*Y*x/8)
    f=x.dot(x)
    slope=2*x.dot(a)/f
    return f/norm,slope,(2*a.dot(a)+4*x.dot(b))/f-slope**2


def counterexample():
    C,_,_=c.reduced()
    v=s.ones(21,1)+s.eye(21)[:,1]
    x=C*v
    T=s.diag(*[v[i]/(2*x[i]) for i in range(21)])
    return T,x


if __name__=='__main__':
    with Path(__file__).with_name('response.csv').open('w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['model','mask','baseline','log_slope','log_curvature'])
        for label,r in [('ideal',1),('r=3/5',s.Rational(3,5)),('nonuniform',s.Rational(3,5))]+[
                    (str(m)+'pi',s.Float(c.retained(m),25)) for m in (1,9,333,2925)]:
            args=counterexample() if label=='nonuniform' else ()
            for weight in [1,2]:
                out.writerow([label,'E' if weight==1 else 'U',*[float(v) for v in response(r,weight,*args)]])
