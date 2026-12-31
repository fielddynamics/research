"""Reported constants in SI. Bare and corrected G hypotheses kept separate."""
import math
from math import sqrt,pi
c=299792458.
hbar=6.62607015e-34/(2*pi)
eV=1.602176634e-19
m=9.1093837139e-31
alpha=1/137.035999177
G0=6.67430e-11
xi=hbar/(m*c)
tau=xi/c
A=hbar**2/(sqrt(2)*m)
gn=m*c*c/(3*sqrt(2))
ms=hbar*hbar/(2*A)
k=17/13*alpha**21
G=k*hbar*c/m**2
print('xi m, tau s, A J m², gn J, gn keV, m*/me',xi,tau,A,gn,gn/eV/1000,ms/m)
assert math.isclose(sqrt(6*A*gn)/hbar,c) and math.isclose(sqrt(A/(3*gn)),xi)
for tag,g in [('bare',G),('with proposed correction',G*(1+alpha/(2*pi))),('nominal',G0)]:
    ell=sqrt(hbar*g/c**3)
    gamma=4*pi*ell**2*c
    print(tag,'G',g,'ppm',1e6*(g/G0-1),'ell m',ell,'Gamma m³/s',gamma,'K',ell**2/xi**2)
    assert math.isclose(gamma,4*pi*g*m*tau)
    assert math.isclose(ms*gamma/(4*pi*hbar)*sqrt(2)*c**2,g*m)
    for a in [xi,ell]:
        J=A/a**2
        print('a m',a,'J/Em',J/(m*c*c),'J/(gn)',J/gn,'Gamma/(4 pi a² c)',gamma/(4*pi*a*a*c))
    print('phase at xi',ms*gamma/(4*pi*hbar*xi),'lapse deficit at xi',g*m/(xi*c**2))
