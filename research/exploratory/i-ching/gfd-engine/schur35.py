"""Static intertwiners, dual-chamber and three-sweep controls on the register."""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import expm,block_diag
from weights34 import frames
from cycle34 import gate_rotation
from reference.gfd64.model import act,c,u,k,chi
from transfer31 import S as surface,W,U,Q,J,K
from gravity_units import alpha

def check(a,b=0):
    assert np.linalg.norm(a-b)<1e-10
def star(a):return a.conj().T
def projector(a):return a@star(a)
def comm(a,b):return np.linalg.norm(a@b-b@a)
def basis(a):
    u,s,_=np.linalg.svd(a,full_matrices=False)
    return u[:,s>1e-9]

def run():
    F,odd,_=frames()
    q,V,C=gate_rotation()
    G,P,M=np.hsplit(F,3)
    check(G,V/np.sqrt(192))
    E=act((0,2,1,3))
    R=act((0,3,1,2))
    S=np.eye(64)[:,16*(c^u^k)+4*u+k]
    I=np.eye(64)
    # Extend the parity sign identically on each projective Walsh triple.
    T=(I-2*projector(F[:,np.tile(odd,3)])).real
    check(S@T@G,G@C)
    check(projector(E@P),projector(M))
    for x,y in [(E,S),(T,S),(T,E)]:check(comm(x,y))
    check(star(P)@M)
    Jrot=np.hstack((P,M))
    z=np.exp(2j*np.pi/3)
    pair=[q.index(t) for t in [(2,3,1),(3,2,1)]]
    check((G[:,pair[0]]-G[:,pair[1]])/np.sqrt(2),chi/np.sqrt(24))
    ranks=[];L=np.zeros((64,64),complex)
    for m in [0,1,-1]:
        B=(I+z**-m*S+z**m*S.T)/3
        dims=[basis(B@X).shape[1] for X in (G,P,M)]
        assert dims==[9 if m==0 else 6,7,7]
        for e in [1,-1]:
            for s in [1,-1]:
                D=B@(I+e*E)@(I+s*T)/4
                g=basis(D@G)
                r=basis(D@Jrot)
                a,b=g.shape[1],r.shape[1]
                assert b>=a
                ranks.append([m,e,s,a,b])
                if m==0:
                    L+=basis(D.real@projector(Jrot).real)[:,:a]@basis(D.real@G.real).T
                if m==1:
                    l=r[:,:a]@star(g)
                    L+=l+l.conj()
    check(L.imag)
    L=L.real
    check(L.T@L,projector(G))
    check(projector(Jrot)@L,L)
    H=L+L.T
    for a in [S,E,T]:check(comm(a,H))
    assert comm(R,H)>1
    A=projector(G).real
    Pg=projector(G[:,pair]).real
    X=G[:,pair].real
    check(projector(S@X),Pg)
    ha=np.block([[0*A,A],[A,0*A]])
    check(comm(ha,block_diag(R,R)))
    # A symmetry-compatible hybrid uses both rotating spaces.
    L19=L@(A-Pg)
    hh=np.block([[L19+L19.T,Pg],[Pg,0*A]])
    for h in (ha,hh):
        for a in [S,E,T]:check(comm(h,block_diag(a,a)))
    for ang in [.37,np.arccos(np.sqrt(alpha))]:
        for h in [H,ha,hh]:
            B=star(G)@expm(-1j*ang*h)[:64,:64]@G
            check(B,np.cos(ang)*np.eye(21))
            assert abs(2*np.linalg.slogdet(B)[1]-21*np.log(np.cos(ang)**2))<1e-9
        B=star(G)@expm(-1j*ang*(L19+L19.T))@G
        check(np.linalg.svd(B,compute_uv=False),np.r_[1,1,np.repeat(np.cos(ang),19)])
    # Removing a different symmetric gate direction in place of the even Pascal partner
    # is allowed for sigma alone. No unique kernel follows from its multiplicities.
    assert np.linalg.norm(S@G[:,q.index((1,1,1))]-G[:,q.index((1,1,1))])<1e-12
    # One protected doublet: sigma=diag(1,zeta), rotated Pauli-X sweeps.
    sweep=[]
    sig=np.diag([1,z])
    for angle in [.37,np.pi/2]:
        pulse=expm(-1j*angle*np.array([[0,1],[1,0]]))
        pulses=[np.linalg.matrix_power(sig,j)@pulse@np.linalg.matrix_power(sig,-j) for j in range(3)]
        D=pulses[2]@pulses[1]@pulses[0]
        check(star(D)@D,np.eye(2))
        check(abs(D[1,0])**2,np.sin(angle)**6)
        assert comm(D,sig)>1e-3
        sweep.append(dict(angle=float(angle),retained=float(abs(D[0,0])**2),defect=float(comm(D,sig))))
    # Native linear corner Hamiltonian and direct A-B cut
    B=U@W+Q@J
    native=np.block([[surface,B.T],[B,K]])
    check(comm(native,block_diag(R,R,np.eye(6)[:,[2,0,1,5,3,4]])))
    signed=np.zeros((134,2))
    signed[:64,0]=signed[64:128,1]=chi/np.sqrt(24)
    check(native@signed,signed@np.array([[3,-2],[-2,3]]))
    # A different extension (identity outside G) leaves no odd rotating target.
    T0=I-2*projector(G[:,odd])
    check(T0@Jrot,Jrot)
    assert basis((I-T0)@G).shape[1]==4
    records=[]
    for tag,h in [('full',native.copy()),('core_only',native.copy()),('direct_only',native.copy())]:
        if tag=='core_only':h[:64,64:128]=h[64:128,:64]=0
        if tag=='direct_only':h[:128,128:]=h[128:,:128]=0
        inputs=np.zeros((134,2))
        inputs[:64]=np.column_stack([X[:,0]-X[:,1],X[:,0]+X[:,1]])/np.sqrt(2)
        evolved=expm(-1j*h)@inputs
        dst=evolved[64:128]
        powers=lambda Y:np.sum(abs(Y)**2,axis=0).tolist()
        a=expm(-1j*h)[:64,:64]
        check(star(Jrot)@a@G)
        check(star(Jrot)@expm(-1j*h)[64:128,:64]@G)
        records.append(dict(test=tag,B=powers(dst),core=powers(evolved[128:]),pair=powers(X.T@dst),
                         sigmaDefect=float(comm(S,h[:64,:64]))))
    assert records[1]['B'][0]<1e-25 and records[0]['B'][0]>.001
    # Uniform retention implies the signed input retains exactly alpha.
    # Its two-dimensional invariant subspace gives all candidate times.
    eta=np.arccos(np.sqrt(alpha))
    times=sorted((k*np.pi+sign*eta)/2 for k in range(1+int(48/np.pi)+1)
                 for sign in (-1,1) if 0<=k*np.pi+sign*eta<=48)
    checks=[]
    for t in times:
        Paa=expm(-1j*native*t)[:64,:64]
        Y=star(G)@Paa@G
        powers=np.linalg.svd(Y,compute_uv=False)**2
        check(np.linalg.norm(star(G)@Paa@signed[:64,0])**2,alpha)
        check(np.min(abs(powers-alpha)))
        assert powers[0]>.5
        checks.append(dict(t=t,minimum=powers[-1],maximum=powers[0]))
    return dict(alpha=alpha,candidates=checks,columns=['sigma','exchange','parity','gate','both_rotating'],multiplicities=ranks,
                singleRank=21,extraRDefect=float(comm(H,R)),sweeps=sweep,native=records)
if __name__=='__main__':print(json.dumps(run(),indent=2))
