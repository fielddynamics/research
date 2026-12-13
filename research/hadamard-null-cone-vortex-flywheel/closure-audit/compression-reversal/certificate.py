"""Outward-rounded interval proof for the pulse endpoint. Uses only Python integers."""
from math import isqrt

S=1<<180
D=36
M=50
def point(x): return (x*S,x*S)
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def sub(x,y): return (x[0]-y[1],x[1]-y[0])
def mul(x,y):
    a,b=x
    c,d=y
    z=(a*c,a*d,b*c,b*d)
    return min(z)//S,-((-max(z))//S)
def div(x,n):
    assert n>0
    return x[0]//n,-((-x[1])//n)
def scale(x,n): return (x[0]*n,x[1]*n) if n>=0 else (x[1]*n,x[0]*n)
def inv(x):
    assert x[0]>0
    return S*S//x[1],-((-S*S)//x[0])
def sqrt(x):
    assert x[0]>=0
    return isqrt(x[0]*S),isqrt(x[1]*S)+1
def sq(x): return mul(x,x)
def frac(a,b): return div(point(a),b)

N=div(add(point(2),sqrt(frac(2,5))),3)
K0=sub(sub(frac(47,10),scale(N,3)),frac(5,14))
J=frac(31,100)
def conv(a,b,n):
    lo=hi=0
    for i in range(n+1):
        l,h=mul(a[i],b[n-i])
        lo+=l
        hi+=h
    return lo,hi

# Coefficients are scaled by the step h to the corresponding power.
# Absolute (unscaled) Taylor coefficient bounds B_k = 10^k for X,Y,z
# and 13 B_k for U,P hold throughout 0..12. See README.
error=-((-13*S*10**(D+1))//M**(D+1))
def advance(state,L):
    x,y,z,u,p=([i] for i in state)
    a=[]
    for n in range(D):
        a.append(add(mul(L,z[n]),div(u[n],2)))
        den=M*(n+1)
        x.append(div(scale(conv(a,y,n),-1),den))
        y.append(div(sub(conv(a,x,n),scale(z[n],2)),den))
        z.append(div(scale(y[n],2),den))
        u.append(div(p[n],den))
        p.append(div(sub(z[n],u[n]),den))
    return [(sum(k[0] for k in v)-error,sum(k[1] for k in v)+error) for v in (x,y,z,u,p)]

def display(name,x):
    # Truncate the displayed lower endpoint down, upper endpoint up.
    f=10**10
    print(name,"[",x[0]*f//S,",",-((-x[1]*f)//S),"] x 10^-10")

def certify(c,steps,margin):
    print("Exterior coefficient",c[0]/S,"pulse length",steps/M)
    K=sub(K0,scale(c,2))
    L=sub(K,frac(1,2))
    x0=mul(scale(J,2),inv(K))
    z0=scale(sqrt(sub(sq(N),sq(x0))),-1)
    assert N[1]<S and 0<L[0]<L[1]<frac(13,10)[0] and steps<=12*M
    state=[x0,point(0),z0,z0,point(0)]
    for _ in range(steps):
        state=advance(state,L)
    x,y,z,u,p=state
    E=sub(sub(div(add(sq(p),sq(sub(u,z))),8),mul(J,x)),div(mul(K,sq(z)),4))
    Ez=scale(mul(J,N),-1)
    if mul(N,L)[0]>scale(J,2)[1]:
        Eu=scale(add(div(mul(L,sq(N)),4),mul(sq(J),inv(L))),-1)
    else:
        assert mul(N,L)[1]<scale(J,2)[0]
        Eu=Ez
    for label,interval in zip(["X","Y","z","U","P","E","Ez","Eu"],state+[E,Ez,Eu]):
        display(label,interval)
    assert z[0]>0 and u[0]>0
    assert E[1]<min(Ez[0],Eu[0])
    assert min(Ez[0],Eu[0])-E[1]>frac(margin,1000)[1]
    print("Positive z and U certified for all times after release.")

def run():
    certify(point(0),600,49)
    for c,m in [(point(0),7),(frac(1,4),25),(frac(1,3),3)]:
        certify(c,587,m)

if __name__=="__main__":
    run()
