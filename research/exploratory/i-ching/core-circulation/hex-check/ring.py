"""Cross-check the six spatial Fano labels against the Study 31 dynamical core."""
import json
from pathlib import Path
import subprocess
import numpy as np
from scipy.linalg import block_diag
from closure import F, R, L, G, gammas
from classical36 import C, S, pair, linear_cell
from transfer31 import axes, Q, K, pairs

root = Path(__file__).resolve().parent
def check(x, y):
    np.testing.assert_allclose(x, y, atol=2e-12, rtol=1e-12)

# Bits of the displayed strings run bottom to top. Ordered axes are +x,-z,+y,-x,+z,-y.
labels = ['100','110','010','011','001','101']
bits = np.array([list(s) for s in labels],int)
ring = F[:,bits @ [1,2,4]]
P = np.eye(6)[:,[0,5,1,3,2,4]]
shift = np.roll(np.eye(6),1,axis=0)
modes = np.exp(2j*np.pi*np.outer(range(6),range(6))/6)/np.sqrt(6)
ax = P.T @ axes
A = linear_cell()
turn = P @ shift.T @ shift.T @ P.T
symmetry = block_diag(R,R,turn)
T = F[:,7]
w = F[:,0]
standing = L @ T
hand = (R.T-R) @ standing / np.sqrt(3)
positive = (standing+1j*hand)/np.sqrt(2)
negative = positive.conj()

def exact():
    # Face boundary. Edge direction is increasing vertex index.
    faces = [(1,2,3),(0,3,2),(0,1,3),(0,2,1)]
    edges = [(a,b) for a in range(4) for b in range(a+1,4)]
    bd = np.zeros((6,4),int)
    for j,face in enumerate(faces):
        for a,b in zip(face,face[1:]+face[:1]):
            bd[edges.index(tuple(sorted([a,b]))),j] = 1 if a<b else -1
    check(bd @ np.ones(4),0)
    assert np.linalg.matrix_rank(bd)==3
    check(bd @ [3,2,2,2],bd[:,0])
    proj = np.eye(3)-np.ones((3,3))/3
    check((2*bits-1)@proj,2*ax@proj)
    check((ax@proj)@ax.T,(2/3)*np.cos(np.subtract.outer(range(6),range(6))*np.pi/3))
    check(bits+np.roll(bits,3,axis=0),1)
    check(abs(bits-np.roll(bits,1,axis=0)).sum(axis=1),1)
    check(ring.T@S@ring,shift.T@shift.T)
    check(R@ring,ring)
    # Signed curl in the oriented (x,xy,y,yz,z,zx) frame for equal K components.
    oriented = np.eye(8)[:,bits@[1,2,4]] * [1,1,1,1,1,-1]
    curl = oriented.T @ sum(gammas) @ oriented
    check(curl,(shift-shift.T)@np.diag([-1,1]*3))
    check(np.prod([curl[(j+1)%6,j] for j in range(6)]),-1)
    check(np.linalg.eigvalsh(curl),np.sqrt(3)*np.array([-1,-1,0,0,1,1]))
    print('Tetrahedral boundary rank 3. Signed curl loop product -1.')
    # Full octahedral block, including edges inside each parity triangle.
    C2 = shift @ shift
    check(P.T@K@P,np.eye(6)-(shift+shift.T+C2+C2.T)/2)
    check(P.T@K@P@modes,modes*[-1,1,2,1,2,1])
    check(P.T@Q@P,modes[:,[2,4]]@modes[:,[2,4]].conj().T)
    check(A@symmetry,symmetry@A)
    # Each unordered contact pair maps to another pair. This checks equivariance
    # of the nonlinear contact law as well as the linear cell.
    perm = symmetry.argmax(axis=0)
    assert {tuple(sorted(p)) for p in pairs} == {tuple(sorted(perm[p])) for p in pairs}
    drive = modes.conj().T @ P.T @ A[128:,:64]
    check((drive@G)[[1,2,4,5]],0)
    for z,j in [(positive,1),(negative,5)]:
        check(abs(drive@z)**2,np.eye(6)[j])
    print('Core eigenvalues -1,1,2,1,2,1. Q = m2 + m4. Joint R symmetry verified.')
    check(C@T,(-T+2*positive+2*negative)/3)
    zeta = np.exp(2j*np.pi/3)
    for eig,child in ((zeta,positive),(zeta.conjugate(),negative)):
        check(R@child,eig*child)
        proj = (np.eye(64)+eig.conjugate()*R+eig*R.T)/3
        check(proj@C@T,2*child/3)
    print('Cuo applied to TIME gives (-T + 2r+ + 2r-)/3')
    print('Squared instantaneous core drive by m for the TIME gate and companions')
    for z in (T,standing,positive,negative):
        print(np.round(abs(drive@z)**2,6))
    # Exact modal weights for axial area moment, including orientation.
    j1 = (shift.T-shift)/(2j)
    j2 = (C2.T-C2)/(2j)
    check(modes.conj().T@(j1+j2)@modes,np.sqrt(3)*np.diag([0,1,0,0,0,-1]))
    check(np.cross(ax,np.roll(ax,-1,axis=0))@np.ones(3),1)
    check(np.cross(ax,np.roll(ax,-2,axis=0))@np.ones(3),1)
    # Quartic projection in the positive gate convention of Study 36.
    print('m, sum(e*f), scaled TIME and symmetric/antisymmetric Pascal force at w0+mode')
    for m in range(6):
        b = modes[:,m]
        diam = b[:3] @ b[3:]
        check(diam,[.5,0,0,-.5,0,0][m])
        z = ring @ b
        check(64*np.sqrt(3)*T@(z*z*w),2*diam)
        check(64*np.sqrt(3)*T@(abs(z)**2*w),(-1)**m)
        field = w+z
        kerr = abs(field)**2*field
        t = 64*np.sqrt(3)*T@kerr
        plus, minus = 64*np.sqrt(3)*np.array([[1,1],[1,-1]])@G[:,pair].T@kerr/np.sqrt(2)
        check(minus,0)
        if m%3:
            check([t,plus],[2*(-1)**m,-np.sqrt(2)])
            check(T@(abs(z)**2*z),0)
        print(m,np.round([diam.real,t.real,plus.real,minus.real],6))

def run():
    sources = {'gate'+str(m):ring@modes[:,m] for m in range(6)}
    sources.update({'TIME':T,'CuoTIME':C@T,'standing':standing,'positive':positive,'negative':negative})
    states = {name:np.pad(z,(0,70)) for name,z in sources.items()}
    for m in [1,2,4,5]:
        states['core'+str(m)] = np.pad(P@modes[:,m],(128,0))
    trials = {}
    for label,base in [('TIME',T),('standing',standing)]:
        for j in [1,2,3,4]:
            eps = 10.**-j
            trial = base + eps*positive
            trial /= np.linalg.norm(trial)
            name = label+'_eps'+str(j)
            states[name] = np.pad(trial,(0,70))
            trials[name] = abs(np.vdot(positive,trial))**2-abs(np.vdot(negative,trial))**2
    payload = {k:[v.real.tolist(),v.imag.tolist()] for k,v in states.items()}
    data = json.loads(subprocess.check_output(['node',str(root/'replay.js')],
                      input=json.dumps(payload),text=True))
    rows = []
    print('case   max core power, max Q power, max absolute perimeter sum, min/max axial moment')
    for key,arr in data.items():
        a = np.array(arr)
        t, dn, de, j1, j2 = a[:,:5].T
        core = a[:,5:11]+1j*a[:,11:17]
        powers = abs(core@modes.conj())**2
        axial = (j1+j2)/np.sqrt(3)
        check(axial,powers[:,1]-powers[:,5])
        assert np.max(abs(dn))<1e-9 and np.max(abs(de))<1e-9
        if key.startswith('gate') or key=='TIME':
            check(powers[:,[1,2,4,5]],0)
        if key in ('standing','CuoTIME'):
            check(axial,0)
        if key in ('core2','core4'):
            check(axial,0)
        if key=='positive':
            assert max(axial)>.01
            first = axial
        if key=='negative':
            check(first,-axial)
        print(key,np.round([max(powers.sum(axis=1)),max(powers[:,2]+powers[:,4]),
                            max(abs(j1)),min(axial),max(axial)],7))
        if key in trials:
            ratio = max(abs(axial))/trials[key]
            print('   initial contrast, peak to initial ratio',trials[key], ratio)
            assert .048 < ratio < .050
        if key in ('positive','negative','TIME','CuoTIME'):
            flow = a[:,17:19]
            core_power = powers.sum(axis=1)
            from scipy.integrate import simpson
            assert abs(simpson(flow.sum(axis=1),x=t)-core_power[-1])<1e-4
            print('    At 0.300, A and B inward rates, axial', *flow[12],axial[12])
            for i in range(2):
                print('    Inward rate range and reversals',i,flow[:,i].min(),flow[:,i].max(),
                      np.sum(flow[1:,i]*flow[:-1,i]<0))
        for r in range(len(t)):
            rows.append([key,t[r],*powers[r],j1[r],j2[r],axial[r],*a[r,17:19],dn[r],de[r]])
    with (root/'measurements.csv').open('w') as out:
        print('seed,t,m0,m1,m2,m3,m4,m5,perimeter,triangles,axial,A_inward,B_inward,norm_error,energy_error',file=out)
        for row in rows:
            print(row[0],*(f'{v:.10g}' for v in row[1:]),sep=',',file=out)
    print('Max norm and energy errors',np.max(abs(np.array([row[-2:] for row in rows])),axis=0))

if __name__=='__main__':
    exact()
    run()
