"""Exact BBP endpoint, hexagram modes and diagonal-axis current on the cube graph."""
import csv
import itertools
from pathlib import Path
import sys
import sympy as sp

ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'test-34-four-gains'))
from verify_gains import save

if not __debug__:
    raise RuntimeError('Run without -O for exact checks.')


def check_poles():
    I=sp.I
    near=[1+I,1-I]
    coefficients=[sp.expand_complex(1-1/p) for p in near]
    assert coefficients==[(1+I)/2,(1-I)/2]
    assert sp.simplify(coefficients[0]/coefficients[1])==I
    assert all(sp.Abs(x)**2==sp.Rational(1,2) for x in coefficients)
    # Compare all conjugate pairs on the upper half of the BBP octagon.
    for p in [1+I,1-I,-1+I,-1-I,sp.sqrt(2),-sp.sqrt(2),I*sp.sqrt(2),-I*sp.sqrt(2)]:
        assert sp.expand(p**8)==16
        c=sp.expand_complex(1-1/p)
        assert (sp.simplify(c+sp.conjugate(c)-1)==0)==(p in near)
    x=sp.Symbol('x',real=True)
    f=1-x/(1+I)
    assert sp.simplify(f+sp.conjugate(f)-(2-x))==0
    assert sp.simplify(2*f*sp.conjugate(f)-1-(1-x)**2)==0
    return coefficients


def check_register():
    with (ROOT.parent/'test-48-mode-routing/modes.csv').open() as file:
        data=list(csv.DictReader(file))
    vertices=[sp.Matrix(v) for v in [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]]
    by_group={}
    support=set()
    for mode in ('responsive','partner'):
        raw={tuple(map(int,r['cell'])):int(r['integer']) for r in data if r['mode']==mode}
        assert len(raw)==64 and sum(v*v for v in raw.values())==12
        for (a,b,c),v in raw.items():
            rotation=tuple([0,3,1,2][d] for d in (a,b,c))
            assert raw[rotation]==v
            if not v:
                continue
            assert (a,b,c) not in support and abs(v)==1
            support.add((a,b,c))
            assert a!=b and min(a,b)>0 and raw[b,a,c]==-v
            assert (c in (a,b))==(mode=='responsive')
            k=6-a-b
            p=(4*vertices[a]+2*vertices[b]+vertices[c])/8
            assert abs(p[k-1])>max(abs(p[j]) for j in range(3) if j!=k-1)
            by_group.setdefault((mode,k),[]).append((p,v))
    assert len(by_group)==6 and len(support)==24
    rows=[]
    for (mode,k),items in sorted(by_group.items()):
        centroid=sum((p for p,v in items),sp.zeros(3,1))/len(items)
        radius=sp.Rational(7 if mode=='responsive' else 5,8)
        assert len(items)==4 and sum(v for p,v in items)==0
        assert centroid==-radius*sp.eye(3)[:,k-1]
        power=sp.Rational(sum(v*v for p,v in items),24)
        assert power==sp.Rational(1,6)
        rows.append(dict(mode=mode,axis='xyz'[k-1],cells=len(items),power=str(power),
                         signed_sum=0,x=str(centroid[0]),y=str(centroid[1]),z=str(centroid[2])))
    save(ROOT/'groups.csv',rows)


def graph():
    faces=[tuple(sign*int(j==k) for j in range(3)) for k in range(3) for sign in (1,-1)]
    sites=[(0,0,0)]+faces+list(itertools.product((1,-1),repeat=3))
    kind=['O']+['F']*6+['A' if x*y*z==1 else 'B' for x,y,z in sites[7:]]
    E,df,ea,eb,ca,cb,h=sp.symbols('E D_f e_A e_B c_A c_B h',real=True)
    hopping=dict(zip('FAB',sp.symbols('t_F t_A t_B',real=True)))
    eps={'A':ea,'B':eb}
    c={'A':ca,'B':cb}
    diag={'F':df,'O':sp.Symbol('D_o',real=True),**eps}
    H=sp.diag(*[diag[k] for k in kind])
    def dot(a,b):
        return sum(x*y for x,y in zip(a,b))
    for i,j in itertools.combinations(range(15),2):
        if i==0:
            t=hopping[kind[j]]
        elif kind[i]=='F' and kind[j]=='F' and dot(sites[i],sites[j])==0:
            t=h
        elif kind[i]=='F' and kind[j] in c and dot(sites[i],sites[j])==1:
            t=c[kind[j]]
        else:
            continue
        H[i,j]=H[j,i]=t
    edges=[(i,j) for i,j in itertools.combinations(range(15),2) if H[i,j]!=0]
    assert len(edges)==50
    dfsol=E-2*ca**2/(E-ea)-2*cb**2/(E-eb)
    # The full vector family includes the standing control, the two
    # windings and the quarter-turn states in the coordinate planes.
    a=sp.symbols('a_x a_y a_z')
    v=sp.Matrix([0 if k=='O' else dot(p,a)*(1 if k=='F' else c[k]/(E-eps[k]))
                 for k,p in zip(kind,sites)])
    assert all(sp.cancel(x.subs(df,dfsol))==0 for x in (H*v-E*v))
    # Projection along +111. Ordered rays are +x,-z,+y,-x,+z,-y.
    rays=[faces[i] for i in [0,5,2,1,4,3]]
    def project(p):
        return tuple(3*x-sum(p) for x in p)
    def ray(p):
        if project(p)==(0,0,0):
            return None
        return next(k for k,q in enumerate(rays)
                    for scale in [1,2] if project(p)==tuple(scale*t for t in project(q)))
    # Compute sectors for every off-axis site.
    sector=[ray(p) for p in sites]
    omega=(-1+sp.sqrt(3)*sp.I)/2
    result=[]
    for d in (0,1,-1):
        w=sp.expand(omega**(d%3))
        b=sp.Matrix([1,w,sp.expand(w*w)])
        assert sp.Matrix([b[1],b[2],b[0]])==sp.expand(w*b)
        # A proposed assembly of the BBP coefficients on cyclic ring planes.
        cp,cm=check_poles()
        rings=[sp.Matrix([0,cm,cp]),sp.Matrix([cp,0,cm]),sp.Matrix([cm,cp,0])]
        combined=sp.expand(sum((b[j]*rings[j] for j in range(3)),sp.zeros(3,1)))
        assert combined[0]!=0 and sp.expand(combined-combined[0]*b)==sp.zeros(3,1)
        psi=v.subs(dict(zip(a,b)))
        assert all(sp.expand_complex(abs(x)**2)==1 for x in psi[1:7])
        if d:
            xi=-sp.expand(w*w)
            assert sp.expand(xi**2)==w and sp.expand(xi**3)==-1
            for k,p in enumerate(rays):
                assert sp.expand(psi[sites.index(p)]-xi**k)==0
            assert all(sp.expand((4-z)*(4-sp.conjugate(z)))==n
                       for z,n in [(xi,13),(sp.I,17),(w,21)])
            assert all(sp.expand(psi[i])==0 for i,k in enumerate(sector) if k is None)
        flux=[0]*6
        for i,j in edges:
            current=sp.simplify(2*sp.im(sp.conjugate(psi[j])*H[j,i]*psi[i]))
            if current==0:
                continue
            assert d and sector[i] is not None and sector[j] is not None
            start,end=sector[i],sector[j]
            if (end-start)%6>3:
                start,end,current=end,start,-current
            span=(end-start)%6
            assert span in (1,2)
            for step in range(span):
                flux[(start+step)%6]+=current
        wanted=-d*sp.sqrt(3)*(E-df+3*h)
        assert all(sp.cancel(t-wanted.subs(df,dfsol))==0 for t in flux)
        result.append(dict(phase_index=d,core_share='1/6',time_corners_dark=int(d!=0),
                           cuts_checked=len(flux),current_per_core_site_power=str(wanted)))
    save(ROOT/'current.csv',result)


def run():
    check_poles()
    check_register()
    graph()
    print('PASS: pole factors, 24 occupied cells, 6 groups, 15 sites, 50 bonds and 18 cuts.')
    if '--plot' in sys.argv:
        plot()

def plot():
    import numpy as np
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    ink,muted,green,blue,rust='#142f46','#476174','#007769','#375fa3','#aa4125'
    fig=plt.figure(figsize=(9.4,11.4))
    def label(x,y,s,size=11,c=ink,b=False):
        fig.text(x,y,s,va='center',fontsize=size,color=c,weight='bold' if b else 'normal')
    def panel(x):
        ax=fig.add_axes([x,.505,.382,.282])
        ax.set_aspect('equal')
        ax.set_xlim(-1.58,1.58)
        ax.set_ylim(-1.45,1.45)
        ax.axis('off')
        return ax
    label(.063,.954,'FIELD DYNAMICS    /    SHELL CLOSURE LAB                                                       TEST 54',10,green,True)
    label(.063,.911,'The BBP poles and the octahedral core',22,ink,True)
    label(.063,.87,'Two near neighbours give a quarter turn. A circulating state also needs phase differences across axes.',10.4,muted)
    label(.065,.808,'01    A mirror plane of the core',13,ink,True)
    label(.543,.808,'02    View along the TIME axis',13,ink,True)
    a=panel(.065)
    a.plot([-1,1,1,-1,-1],[-1,-1,1,1,-1],ls='--',lw=1,color='#becad1')
    a.fill([1,0,-1,0],[0,1,0,-1],fc='#eaf1f3',ec=muted,lw=1.4)
    a.scatter([0,-1,0],[1,0,-1],s=34,color=ink,zorder=3)
    a.scatter([-1,-1],[1,-1],s=55,color='#adbcc5')
    for sign,col in [(1,green),(-1,blue)]:
        a.plot([0,1,1],[0,sign,0],color=col,lw=1.7)
        a.scatter(1,sign,s=65,color=col,zorder=3)
        a.text(1,1.23*sign,'1 + i' if sign>0 else '1 − i',color=col,va='center',ha='center',weight='bold')
        a.text(.81,.59*sign,'45°',color=col,fontsize=9,ha='center')
    a.annotate('',(1,0),(0,0),arrowprops=dict(color=rust,arrowstyle='-|>',lw=2))
    a.scatter(0,0,s=33,color=ink,zorder=4)
    a.text(-.1,-.15,'0',ha='right',color=ink)
    a.text(1.12,0,'1',va='center',color=ink)
    a.text(-1,1.23,'−1 + i',color=muted,ha='center',va='center')
    a.text(-1,-1.23,'−1 − i',color=muted,ha='center',va='center')
    b=panel(.537)
    phi=np.arange(6)*np.pi/3
    pt=np.stack([np.cos(phi),np.sin(phi)],axis=1)
    for j,k in itertools.combinations(range(6),2):
        if k-j!=3:
            b.plot(*pt[[j,k]].T,color='#b6c6d1' if (k-j)%2==0 else muted,lw=1.3)
    for j,(x,y) in enumerate(pt):
        col=green if j%2==0 else blue
        b.scatter(x,y,s=850,color=col,zorder=3)
        b.text(x,y,str(j*60)+'°',ha='center',va='center',fontsize=8.6,color='white',weight='bold')
        b.text(1.34*x,1.36*y,['+x','−z','+y','−x','+z','−y'][j],color=ink,ha='center',va='center',weight='bold')
    b.scatter(0,0,s=60,fc='white',ec=ink)
    label(.067,.484,'The red path runs from the centre to the vertex.',9.5,muted)
    label(.545,.484,'Each site holds 1/6 of the six-site power.',9.5,muted)
    label(.067,.437,r'$1-1/(1\pm i)=(1\pm i)/2$',16,green)
    label(.545,.437,r'$(b_x,b_y,b_z)=(1,\omega,\omega^2)$',16,green)
    label(.066,.38,'03    Three phase steps in the construction',14,ink,True)
    for j,(ang,value,title) in enumerate([('60°','13','Adjacent projected rays'),('90°','17','Near-pole coefficient ratio'),('120°','21','Cyclic axis permutation')]):
        x=.065+.294*j
        fig.add_artist(Rectangle((x,.259),.279,.082,color='#ecf3f5',zorder=-1))
        label(x+.013,.315,ang+'    →    '+value,14,green,True)
        label(x+.013,.281,title,9,ink)
    label(.066,.228,'Each value equals |4 − exp(iφ)|². These angles describe different operations in the model.',10,muted)
    label(.066,.172,'What the algebra fixes',12,ink,True)
    label(.066,.142,'Reversing the three-axis phase reverses the current. Driving all three rings in phase gives zero current.',10)
    label(.066,.109,'The 64-cell read has six equal groups, but their centres lie on only three rays. Transferring the read',10)
    label(.066,.087,'to the six vertices and selecting a winding direction require additional dynamics.',10)
    label(.066,.042,'Exact register and 15-site graph identities  /  No nuclear energy scale assumed',9,muted)
    for ext in ('pdf','png'):
        fig.savefig(ROOT/('bbp-core.'+ext),dpi=180)
    plt.close(fig)


if __name__=='__main__':
    run()
