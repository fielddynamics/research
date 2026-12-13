"""Highest azimuth at orders 1 to 4, obtained directly from the AQUAL PDE.

z = eps (sin(colatitude) exp(i phi))^3 / (2 sqrt(54)). Lower Fourier
orders cannot contribute to azimuth 3n at order n. The variables below are
coefficients, not derivatives with factorials. No nonlinear-solver outputs used.
"""
from math import factorial
import numpy as np
from scipy.interpolate import BarycentricInterpolator
from radial import save,aq,profiles

def mul(a,b,n):
    return sum(a[j]*b[n-j] for j in range(n+1))

def force(n,b,r,x,mu,u,v):
    # Exclude the unknown u[n], whose linear response is on the LHS.
    radial=[x]+v[1:n]+[0.]
    angular=[0.]+[3*i*u[i]/r for i in range(1,n)]+[0.]
    slope=[x]
    shares=[mu]
    vac=[1-mu]
    power=[vac[0]**(1+b)]
    for i in range(1,n+1):
        square=mul(radial,radial,i)-mul(angular,angular,i)
        slope.append((square-sum(slope[k]*slope[i-k] for k in range(1,i)))/(2*x))
        # mu = slope * (1-mu)^(1+b)
        rest=sum(vac[k]*vac[i-k] for k in range(1,i)) if b else 0.
        known=rest*x+sum(slope[k]*power[i-k] for k in range(1,i+1))
        shares.append(known/(1+x*(1+b)*vac[0]**b))
        vac.append(-shares[-1])
        power.append(rest+(1+b)*vac[0]**b*vac[-1])
    radial_source=mul(radial,shares,n)
    angular_source=sum(k*shares[n-k]*u[k]/n for k in range(1,n))
    return radial_source,angular_source

def hierarchy(m,b,S=8.,N=65):
    # Log-radius Chebyshev grid. Use radial derivatives for the field equations.
    t=np.pi*np.arange(N)/(N-1)
    r=S**((1-np.cos(t))/2)
    w=(-1.)**np.arange(N)
    w[[0,-1]]*=.5
    log_r=np.log(r)
    D=(w[None,:]/w[:,None])/(log_r[:,None]-log_r[None,:]+np.eye(N))
    D=(D-np.diag(D.sum(axis=1)))/r[:,None]
    mu,A,_,_=aq.material(r,m,b)
    x=mu/(1-mu)**(1+b)
    u,v=[None],[x]
    for n in range(1,5):
        eigen=3*n*(3*n+1)
        Jr,Jt=force(n,b,r,x,mu,u,v)
        L=D@((r*r*A)[:,None]*D)-np.diag(eigen*mu)
        rhs=-D@(r*r*Jr)+eigen*Jt
        L[[0,-1]]=np.eye(N)[[0,-1]]
        rhs[[0,-1]]=[float(n==1),0.]
        u.append(np.linalg.solve(L,rhs))
        v.append(D@u[n])
    # Taylor coefficients for the implicit level surface: x is Phi_0'.
    table={}
    for i in range(5):
        if i:
            table[i,0]=u[i]
        der=v[i]
        for j in range(1,5-i):
            table[i,j]=der/factorial(j)
            der=D@der
    interp=BarycentricInterpolator(log_r,np.column_stack(list(table.values())),wi=w)
    def read(R):
        coeff=dict(zip(table,interp(np.log(R))))
        shift=np.zeros(5)
        for n in range(1,5):
            # At this stage shift[n] and all higher coefficients are zero.
            # Compose the Taylor series in the unknown radial shift.
            powers={1:shift}
            for k in range(2,n+1):
                powers[k]=np.convolve(powers[k-1],shift)[:5]
            terms=sum(weight*powers[k][n-i] for (i,k),weight in coeff.items()
                      if 1<=k<=n-i)
            shift[n]=-(coeff[n,0]+terms)/coeff[0,1]
        return dict(U=coeff[1,0],V6=coeff[2,0],U3=coeff[3,0],U4=coeff[4,0],
                    g1=shift[1],g2=shift[2],g3=shift[3],g4=shift[4],
                    kappa=R*shift[2]/shift[1]**2,chi=-R*shift[4]/(4*shift[2]**2))
    return read

if __name__=='__main__':
    rows=[]
    for S in [3.,8.,16.]:
        for b in [0,1]:
            for m in [.1,.25,.35,.45,.5,.65,.75,.9]:
                ref=profiles(m,b,S)
                f=hierarchy(m,b,S,65)
                g=hierarchy(m,b,S,89)
                for R in [1.2,1.5,2.,.85*S]:
                    d=g(R)
                    base=ref(R)
                    rows.append(dict(S=S,branch=b,share=m,r=R,**d,
                        stability=abs(d['chi']-f(R)['chi']),kappa_error=abs(base['kappa']-d['kappa'])))
    save('highest_modes.csv',rows)
    for r in rows:
        if r['S']==8 and r['r']==2 and r['share']==.5:
            print(r)
    for name in ['chi','kappa_error','stability']:
        print(name,min(row[name] for row in rows),max(row[name] for row in rows))
