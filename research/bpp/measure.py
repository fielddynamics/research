"""Generate the numerical witnesses independently of the test assertions."""
import csv
from pathlib import Path

import numpy as np

import boundary as b
import scattering as sc
import clock


def table(name,rows):
    with Path(name).open("w", newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    mat,s=b.network()
    e=b.chain_embedding(b.compact())/np.sqrt(24)
    t0,pivot,t1=b.calibrate()
    result=b.evolution(mat,s,e[:,:2],[t0,pivot,t1])
    print("Coordinates",mat.shape[0],"nonzero entries",mat.nnz)
    for t,v in zip((t0,pivot,t1),result):
        out=v.reshape(27,2,36,2)[:,1,16:32].reshape(-1,2)
        ports=out@np.array([[1j,-1j],[1,1]])/np.sqrt(2)
        print("time, forward and reverse B1 powers",t,*np.sum(abs(ports)**2,axis=0))
    source=result[-1].reshape(27,2,36,2)[:,1,16:32].reshape(-1,2)
    records=[]
    for theta in np.linspace(0,np.pi,19):
        a,t=np.cos(theta/2),np.sin(theta/2)
        def power(eps):
            return np.linalg.norm(source@np.array([1j*t,(1+eps)*a]))**2
        minus,normal,plus=(power(eps) for eps in [-.5,0,.5])
        rate=(plus-minus)/normal
        y=1-a/(1+t)
        kernel=4*rate/(1+(1-y)**2)
        compare=(4-2*y**3-y**4-y**5)/(1-y**8/16)
        records.append(dict(phase=theta,minus=minus,normal=normal,plus=plus,
                            rate=rate,y=y,kernel=kernel,error=abs(kernel-compare)))
    table("response.csv",records)
    print("Largest absolute kernel error",max(r["error"] for r in records))
    print("Exact leading minors",*sc.contrast_certificate(),sep="\n")
    records=[]
    for gamma in [.5,1.,2.]:
        f=sc.search(gamma)
        matrix=sc.scatter(f,gamma)
        normalized=sc.phase_normalize(matrix)
        err=np.max(abs(normalized-(np.ones((4,4))/2-np.eye(4))))
        print("lead strength, frequency, max error",gamma,f,err)
        for (i,j),el in np.ndenumerate(matrix):
            records.append(dict(gamma=gamma,frequency=f,row=i,column=j,
                                real=el.real,imag=el.imag,
                                corrected_real=normalized[i,j].real,
                                corrected_imag=normalized[i,j].imag))
    table("scattering.csv",records)
    for k in [1,clock.sp.Rational(1,2)]:
        n=clock.shortest_period(k)
        print("visibility, normalized period, first subdivision, harmonics",
              k,n,clock.first_subdivision(n),clock.harmonics(k))


if __name__=="__main__":
    main()
