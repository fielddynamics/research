"""Joint certificates. Run from any working directory with Node, SymPy and mpmath."""
from itertools import permutations, product
from pathlib import Path
import json
import subprocess
import sympy as sp
from mpmath import mp
from reference.gfd64.model import chi, index

def tile(a,b):
    i,j,k=[2*(a>>d&1)+(b>>d&1) for d in (2,1,0)]
    return index[i^j^k,i,j]

def dual():
    bonds=[(x,x^d) for x in range(8) for d in (1,2,4) if x&d]
    D=sp.Matrix(8,12,lambda i,j:int(i==bonds[j][0])-int(i==bonds[j][1]))
    assert D.rank()==7
    routes=[]
    def coordinate(a):
        return sp.Matrix([2*int(bool(a&d))-1 for d in (4,2,1)])
    axes={i:(coordinate(7 if i in [1,2,4] else 0)+coordinate(i))/2 for i in range(1,7)}
    for a,b,c in permutations((1,2,4)):
        cube=(7,a+b,b,0)
        path=(a,b,a+b,7-a)
        sign=int(chi[tile(a,b)])
        assert sign
        assert [u^v for u,v in zip(cube,cube[1:])]==[c,a,b]
        # Count addresses lost along each nested subcube. The removed
        # subsets partition the seven nonzero binary words.
        sub=[{i for i in range(8) if (i&v)==i} for v in cube]
        assert [len(x-y) for x,y in zip(sub,sub[1:])]==[4,2,1]
        assert sub[3]=={0}
        for (x,y),(u,v) in zip(zip(path,path[1:]),zip(cube,cube[1:])):
            assert chi[tile(x,y)]==sign
            # The two cube corners incident on both of these octahedral vertices.
            assert {i for i in range(8) if all(coordinate(i).dot(axes[j])==1 for j in (x,y))}=={u,v}
        routes.append((cube,path,sign))
    assert sorted(p for _,p,_ in routes if list(p)==sorted(p))==[(1,2,3,6),(1,4,5,6)]
    signs=sp.Matrix([s for _,_,s in routes])
    print('Cube / core / signed orientation')
    for cube,path,s in routes: print(''.join(map(str,cube)),''.join(map(str,path)),s)
    def flow(flux):
        F=sp.zeros(12,6)
        for j,(cube,_,_) in enumerate(routes):
            for e,w in zip(zip(cube,cube[1:]),flux):
                F[bonds.index(e),j]=w
        return F
    for flux,rank in [((1,1,1),1),((4,2,2),3),((2,2,1),3),((4,2,1),5)]:
        F=flow(flux)
        assert F.rank()==6 and (D*F).rank()==rank
        assert D*F*signs==sp.zeros(8,1)
        assert all(v==0 if x==7 or y==0 else abs(v)==flux[1] for (x,y),v in zip(bonds,F*signs))
    # Reconstruct all 24 addresses before collapsing dual orientations.
    launch=[0]*64
    for _,path,s in routes:
        for (a,b),w in zip(zip(path,path[1:]),(4,2,1)):
            j=tile(a,b)
            assert not launch[j]
            launch[j]=s*w
    assert sum(bool(x) for x in launch)==18
    for a,b in product(range(8),repeat=2):
        assert sum(launch[tile(x,y)] for x in (a,7-a) for y in (b,7-b))==7*chi[tile(a,b)]
    print('PASS dual incidence, ranks 1/3/3/5, alternating six-cycle and complement reconstruction')
    return routes

def timing():
    a,b,c=sp.symbols('a b c',real=True)
    for k in (1,3,5,7):
        v=[a*sp.cos(k*j*sp.pi/4)+b*sp.sin(k*j*sp.pi/4)+c*((-1)**j-1) for j in range(8)]
        sol=sp.solve([v[0]-4,v[6],v[7]],(a,b,c),dict=True)[0]
        t=[x.subs(sol) for x in v]
        assert sol[b]==0
        # Rational polynomial in u = sqrt(2) q.
        u=sp.Symbol('u')
        p=sp.Poly(sum(x*(u/sp.sqrt(2))**j for j,x in enumerate(t)),u)
        if k in (1,7):
            assert p.all_coeffs()==[-1,-1,-2,0,0,4]
            assert p.eval(1)==0 and p.count_roots(0,sp.oo)==1
        else:
            assert p.all_coeffs()==[1,-1,2,0,0,4]
            assert p.count_roots(0,sp.Rational(3,2))==0
    print('PASS TIME silence and weighted closure exclude the third harmonic and give q = 1/sqrt(2)')

def live():
    code="""
    const c=require('./core_clock'),lab=require('./core_lab'),assert=require('node:assert/strict')
    const paths=lab.routes()
    assert.deepEqual(paths.map(p=>p.path.join('')),['1236','1456'])
    assert.deepEqual(paths.map(p=>p.far),[[2,4],[0,0]])
    const tests=[]
    for(const g of [0,1])for(const r of [3,4,5])for(const h of [.08,.04]){
      const x=c.events(r,g,h)
      tests.push({r,g,h,x,q:c.discount(x)})
    }
    const digits=[0,1,4,127,332,1000,4096].map(n=>[n,c.hex(n,32)])
    console.log(JSON.stringify({tests,digits,walk:c.walk(),taps:lab.selected().taps}))
    """
    data=json.loads(subprocess.check_output(['node','-e',code],cwd=Path(__file__).resolve().parent))
    mp.prec=17000
    for offset,block in data['digits']:
        assert int(block,16)==int(mp.pi*16**(offset+len(block)))%16**len(block)
    print('PASS seven certified 32-digit hexadecimal blocks compared with 17000-bit mpmath through offset 4096')
    first=[0]*64
    for j,step in enumerate(data['walk']['steps'],1):
        assert step['digit']==int(mp.pi*8**j)%8
        i=8*step['a']+step['b']
        if not first[i]: first[i]=j
    assert first==data['walk']['first'] and max(first)==332 and first[26]==332 and min(first)==1
    assert [max(first[8*a+b] for a,b in product(range(8),repeat=2)
                if chi[tile(a,b)] and tile(a,b)//16==f) for f in range(4)]==[209,332,99,36]
    print('PASS all 332 octal transitions. Last pair (3,2), word 032. Signed face coverage times 209, 332, 99, 36.')
    for t,u in zip(data['tests'][::2],data['tests'][1::2]):
        vals=t['x']
        q=t['q']
        delta=max(abs(v['signal']-w['signal']) for v,w in zip(vals,u['x']))
        err=max(abs(v['signal']*q**i-data['taps'][i]) for i,v in enumerate(vals[:8]))
        assert delta<1e-9 and max(abs(v['velocity']) for v in vals)<1e-10
        assert abs(sum(v['signal']*q**i for i,v in enumerate(vals[:8])))<1e-12
        if (t['g'],t['r'])==(0,4):
            assert err<1e-11 and abs(q**-8-16)<1e-10
            assert max(abs(v['time']-i*float(mp.pi)/4) for i,v in enumerate(vals))<1e-11
        else: assert err>.1
        print('g=%d d/b=%d q=%.12g q^-8=%.9g max weight error %.3g step-halving change %.3g' %
              (t['g'],t['r'],q,q**-8,err,delta))

if __name__=='__main__':
    dual()
    timing()
    live()
