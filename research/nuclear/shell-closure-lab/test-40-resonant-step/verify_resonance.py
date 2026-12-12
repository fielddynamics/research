"""Single-frequency, single-bond transfer functions in the exact axial subspace."""
import sys
import json
from pathlib import Path
import sympy as sp
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'test-38-facing-ports'))
import verify_ports as ports
from verify_ports import H,F,cell,opposite,axis,save

if not __debug__:
    raise RuntimeError('Run without -O to check identities.')

x=sp.Symbol('x')
cubic=x**3-4*x**2-x+8
def numerator(f):
    return sp.fraction(sp.cancel(f))[0]


def axis_response():
    # Input to the receiving -111 port, per lateral tile and central tile.
    B=F[opposite(axis)]*sp.Matrix([[1,0],[1,0],[1,0],[0,1]])
    Q=B
    while True:
        extended=Q.row_join(H*Q)
        cols=extended.rref()[1]
        if len(cols)==Q.cols:
            break
        Q=extended[:,list(cols)]
    K=(Q.T*Q).inv()*Q.T*H*Q
    assert Q.cols==12 and Q*K==H*Q
    response=Q*(x*sp.eye(K.rows)-K).inv(method='DM')[:,:2]
    G=response[:8,:].applyfunc(sp.factor)
    returned=(ports.kernels['full']*F[opposite(axis)].T*response).applyfunc(sp.factor)
    assert G[1,:]==G[2,:]==G[4,:] and G[3,:]==G[5,:]==G[6,:]
    return G.extract([0,1,3,7],[0,1]),K,Q,returned


def shape(g):
    a,b,c,d=g
    J=(d+c-a-b)/2
    return sp.factor(J**2/(J**2+((b-a)**2+(d-c)**2)/2))


def maximum(score,forbidden):
    # Search all real stationary points of the continuously extended rational score.
    q=sp.Poly(numerator(sp.diff(score,x)),x)
    candidates=[]
    for (lo,hi),mul in q.intervals(eps=sp.Rational(1,10**36)):
        t=sp.N((lo+hi)/2,55)
        candidates.append((float(score.subs(x,t)),float(t)))
    candidates.append((float(sp.limit(score,x,sp.oo)),None))
    top,where=max(candidates,key=lambda a:a[0])
    assert where is not None and abs(float(forbidden.subs(x,where)))>1e-8
    return dict(stationary_polynomial_degree=q.degree(),real_locations=len(candidates)-1,
                score=top,frequency=where)


def run():
    G,K,Q,returned=axis_response()
    C=sp.Matrix([[-1,1,0,0],[0,0,-1,1]])*G
    det=sp.factor(C.det())
    num=sp.Poly(numerator(det),x).monic().as_expr()
    assert sp.expand(num-(x-2)*cubic)==0
    assert sp.Poly(cubic,x).is_irreducible
    assert sp.gcd(K.charpoly(x).as_expr(),cubic)==1
    assert len(set(G[:,0].subs(x,2)))==1 and C.subs(x,2).rank()==1
    # Paired autonomous cells, even and odd after inversion about the bond midpoint.
    common={}
    for name,W in ports.kernels.items():
        link=F[axis]*W*F[axis].T
        for sign in (-1,1):
            q=(H+sign*link).charpoly(x).as_expr()
            common[name+str(sign)]=str(sp.gcd(q,cubic))
            assert sp.gcd(q,cubic)==1
    filtered=(G*sp.Matrix([1,6])).applyfunc(sp.factor)
    results={}
    for label,r in [('amplitude',filtered),('intensity',filtered.applyfunc(lambda a:a*a))]:
        t1=numerator(r[1]-r[0])
        t2=numerator(r[3]-r[2])
        common_roots=sp.Poly(sp.gcd(t1,t2),x).monic().as_expr()
        print(label,sp.factor(common_roots))
        assert common_roots==1
        results[label]=maximum(shape(r),sp.factor(K.charpoly(x).as_expr()))
    # Ratio c/l of the required effective drive. The port matrix maps
    # (lateral,central) to ((4*l+c)/9,(3*l+6*c)/9).
    ratio=2*(x-2)/((x-1)*(x+2))
    Y=(G*sp.Matrix([1,ratio])).applyfunc(sp.factor)
    for val in [Y[1]-Y[0],Y[3]-Y[2]]:
        assert sp.rem(numerator(val),cubic,x)==0
    for val in [Y[3]-Y[0],Y[3]+Y[0]]:
        assert sp.gcd(numerator(val),cubic)==1
    # In a definite exchange sector, a single real coupling can rescale the
    # returning drive but cannot rotate its central-to-lateral ratio.
    back=(returned*sp.Matrix([1,ratio])).applyfunc(sp.factor)
    assert back[0]==back[1]==back[2]
    mismatch=sp.factor(back[3]-ratio*back[0])
    assert sp.gcd(numerator(mismatch),cubic)==1
    assert sp.gcd(sp.denom(mismatch),cubic)==1
    assert sp.gcd(numerator(back[0]),cubic)==1
    rows=[]
    for t in sp.nroots(cubic,n=30):
        r=float(ratio.subs(x,t))
        val=np.array(Y.subs(x,t),float).flatten()
        assert abs(val[0]-val[1])+abs(val[2]-val[3])<1e-10
        rows.append(dict(frequency=float(t),drive_ratio=r,incident_ratio=(4*r-3)/(6-r),
                     returned_ratio=float((back[3]/back[0]).subs(x,t)),lower=float(val[0]),upper=float(val[3]),intensity_jump=float(val[3]**2-val[0]**2)))
    save(HERE/'frequencies.csv',rows)
    modes=[]
    U=np.linalg.qr(np.array(Q,float))[0]
    for name,W in ports.kernels.items():
        for sign in (-1,1):
            L=np.array(H+sign*F[opposite(axis)]*W*F[opposite(axis)].T,float)
            w,R=np.linalg.eigh(U.T@L@U)
            V=U@R
            assert np.max(abs(L@V-V*w))<1e-10 and min(np.diff(w))>1e-8
            for j,freq in enumerate(w):
                row=dict(kernel=name,sign=sign,frequency=float(freq))
                for label,power in [('amplitude',1),('intensity',2)]:
                    a,b,c,d=V[[0,1,3,7],j]**power
                    J=(d+c-a-b)/2
                    total=J**2+((b-a)**2+(d-c)**2)/2
                    assert total>1e-16
                    row[label]=float(J**2/total)
                modes.append(row)
    save(HERE/'modes.csv',modes)
    report=dict(return_mismatch=str(mismatch),filtered=results,det=str(det),autonomous_gcd=common,
                filtered_profile=list(map(str,filtered)))
    (HERE/'resonance.json').write_text(json.dumps(report,indent=2)+'\n')
    print(results)



def plot():
    import csv
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    def load(path):
        with (HERE.parent/path).open() as f:
            return list(csv.DictReader(f))
    connected=[r for r in load('test-38-facing-ports/series.csv') if r['case']=='pair_full']
    release=load('test-39-released-field/trace.csv')
    roots=load('test-40-resonant-step/frequencies.csv')
    teal,rust,ink,gray='#007665','#b34822','#102945','#485f74'
    plt.rcParams.update({'pdf.fonttype':42,'font.family':'DejaVu Sans'})
    fig=plt.figure(figsize=(8.5,11))
    page=fig.add_axes([0,0,1,1],xlim=(0,1),ylim=(0,1))
    page.axis('off')
    def txt(x,y,s,size=10,c=ink,b=False,ha='left'):
        page.text(x,y,s,fontsize=size,color=c,weight='bold' if b else 'normal',ha=ha,va='center')
    txt(.07,.952,'NUCLEAR SHELL CLOSURE LAB     /     TESTS 38–40',10,teal,True)
    txt(.07,.902,'What stays after the fields separate?',22,ink,True)
    txt(.07,.862,'Two coupled fields, one initially empty. The full interface is disconnected at time 8.',10.5)
    txt(.07,.811,'Receiver signals',13,ink,True)
    txt(.415,.811,'━  Parity power',10,teal,True)
    txt(.669,.811,'━  TetB minus TetA',10,rust,True)
    txt(.07,.781,'Percent of the initial total squared norm, measured on the eight central triangles',9,gray)
    for j,(left,data,time,end,title) in enumerate([
        (.133,connected,'time',8,'Connected'),
        (.575,release,'elapsed',40,'After release')]):
        ax=fig.add_axes([left,.564,.347,.163])
        for k,c in [('bias',rust),('parity',teal)]:
            ax.plot([float(r[time]) for r in data],[100*float(r[k]) for r in data],c=c,lw=1.5)
        ax.set(xlim=(0,end),ylim=(-1.6,1.6),xticks=np.linspace(0,end,5),yticks=[-1.5,-.75,0,.75,1.5])
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0,colors=gray,labelsize=8,pad=5)
        ax.grid(axis='y',color='#dfe7ef',lw=.7)
        ax.set_axisbelow(True)
        ax.axhline(0,color=gray,lw=.65)
        txt(left,.746,title,10,ink,True)
    txt(.53,.523,'Dimensionless time in each phase',9,gray,False,'center')
    txt(.07,.477,'The receiver retains 1.133% of the initial squared norm in the parity mode.',11,teal,True)
    txt(.07,.449,'The signed intensity difference changes direction. Its long-time mean is exactly zero.',10)
    txt(.07,.391,'Can a neighbor sustain an ideal two-level signal?',13,ink,True)
    txt(.07,.356,'At each solution the returning drive reverses the required central-to-lateral ratio in sign.',10)
    for x,s in [(.07,'Drive frequency'),(.60,'Required ratio'),(.915,'Returned ratio')]:
        txt(x,.313,s,9,gray,True,'left' if x<.1 else 'right')
    for j,row in enumerate(roots):
        for x,k,c in [(.07,'frequency',ink),(.60,'drive_ratio',teal),(.915,'returned_ratio',rust)]:
            txt(x,.279-.035*j,f"{float(row[k]):+.5f}".replace('-','−'),11,c,True,'left' if x<.1 else 'right')
    page.add_patch(Rectangle((.07,.075),.86,.09,color=ink,lw=0))
    txt(.093,.139,'Scope of the result',10,'white',True)
    txt(.093,.112,'The isolated linear field stores parity. A lasting chamber imbalance needs another',9.5,'white')
    txt(.093,.091,'mechanism. These frequencies describe a prescribed drive and have no MeV calibration.',9.5,'white')
    txt(.07,.04,'Native 36-coordinate Hamiltonian   /   72-coordinate pair   /   54-cell network control',8.5,gray)
    for ext in ('pdf','png'):
        fig.savefig(HERE/('transfer.'+ext),dpi=175)
    plt.close(fig)


if __name__=='__main__':
    run()
    if '--plot' in sys.argv:
        plot()
