"""Energy-conditioned ensemble. Confluent divided differences for a uniform complex sphere."""
import mpmath as mp
from balance import bright,H,restriction
from averages import resolvent_numerator,poly
from math import comb


def density(knots,energy):
    """Density of a uniform simplex projection, including repeated knots."""
    knots=sorted(knots)
    n=len(knots)
    diff=[(t-energy)**(n-2) if t>energy else mp.mpf(0) for t in knots]
    for j in range(1,n):
        diff=[(diff[i+1]-diff[i])/(knots[i+j]-t) if knots[i+j]!=t
              else (comb(n-2,j)*(t-energy)**(n-2-j) if t>energy else mp.mpf(0))
              for i,t in enumerate(knots[:-j])]
    return (n-1)*diff[0]


def spectral_data():
    knots=[mp.mpf(-1)]   # one reachable but core-invisible mode
    amplitudes=[]
    for k,count in [(0,1),(1,3),(3,3),(7,1)]:
        f=poly(k)
        coefs=[int(a) for a in f.all_coeffs()]
        num=[int(a) for a in resolvent_numerator(k).all_coeffs()]
        roots=mp.polyroots(coefs)
        weights={}
        for t in roots:
            weights[t]=mp.polyval(num,t)/mp.polyval(coefs,t,derivative=True)[1]
            knots.extend([t]*count)
        amplitudes.append(weights)
    return knots,amplitudes


def moments(energy=0):
    knots,residues=spectral_data()
    n=len(knots)
    f=density(knots,energy)
    def moment(i,j):
        # Different underlying vectors, including orthogonal vectors in one eigenspace.
        return sum(wa*wb*density(knots+[a,b],energy) for a,wa in residues[i].items()
                   for b,wb in residues[j].items())/(n*(n+1)*f)
    M={(i,j):moment(i,j) for i in range(4) for j in range(i,4)
       if i!=j or i in (1,2)}
    vals=[sum(M[tuple(sorted((p.bit_count(),(p^k).bit_count())))] for p in range(8))
          for k in (1,3,7)]
    total=4*(3*vals[0]+3*vals[1]+vals[2])
    w=[v/total for v in vals]
    D=4*(3*w[0]**2+3*w[1]**2+w[2]**2)
    return w,D


if __name__=='__main__':
    for digits in (50,90):
        with mp.workdps(digits):
            w,D=moments()
            print('precision',digits,'energy 0')
            print('per channel by k weight:',*[mp.nstr(y,24) for y in w])
            print('D',mp.nstr(D,24),'excess percent',mp.nstr(100*(28*D-1),15),
                  'worst deviation percent',mp.nstr(max(abs(28*y-1) for y in w)*100,15))
