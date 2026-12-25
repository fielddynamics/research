"""Test 20. Exact barycentric incidence and history-independent packing."""
from collections import defaultdict
from functools import lru_cache
from itertools import product, combinations
from pathlib import Path
import sys
import json
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "test-01-independent-pairs"))
from verify_isotope_benchmark import links, table

S = -np.array([[1,1,1], [1,-1,-1], [-1,1,-1], [-1,-1,1]], dtype=int)  # TetB's tips, xyz = -1
I = np.eye(4,dtype=int)


def geometry(d):
    size = 2**d
    touches = defaultdict(list)
    cells = []
    for number,word in enumerate(product(range(4), repeat=d)):
        origin = np.zeros(4,dtype=int)
        for i in word:
            origin = 2*origin + I[i]
        cells.append(origin+I)
        for vertex in cells[-1]:
            touches[tuple(map(int,vertex))].append(number)
    assert all(len(row) in (1,2) for row in touches.values())
    edges = {tuple(row):key for key,row in touches.items() if len(row)==2}
    assert set(edges)=={(a,b) for a,b,_ in links(d)}
    # Coordinates of the inverted tetrahedron are 1/2 minus the original weights.
    on_grid = 0
    for point in touches:
        x = np.array(point)@S
        other = size//2 - np.array(point)
        assert np.array_equal(other@(-S), x)
        assert (min(other)>=0)==(max(abs(x))<=size and abs(x).sum()<=size)
        doubled = 2*x
        on_grid += int(not (doubled%size).any() and (doubled//size).sum()%2==0)
    outside = {edge for edge,pt in edges.items() if min(pt)==0}
    inner = set(edges)-outside
    wholly_inside = sum(int(cell.min()>0) for cell in cells)
    faces = [sum(int(cell[:,j].min()==0) for cell in cells) for j in range(4)]
    assert faces==[3**d]*4
    assert len(touches)==2*4**d+2
    assert len(inner)==2*4**d-6*3**d+6*2**d-2
    assert wholly_inside==4**d-4*3**d+6*2**d-4
    info = dict(depth=d,cells=len(cells),vertices=len(touches),on_lattice=on_grid,
                per_face=faces[0],strict_interior_cells=wholly_inside,
                contacts=len(edges),exterior=len(outside),interior=len(inner))
    return np.array(cells), edges, outside, info


def mesh():
    # Separate two-level triangulation of the four external faces, sharing edges.
    tiles = [4*I[list(t)] for t in combinations(range(4),3)]
    for _ in range(2):
        fine = []
        for v in tiles:
            mid = (v+np.roll(v,-1,axis=0))//2
            fine.append(mid)
            fine.extend(np.array([v[j],mid[j],mid[j-1]]) for j in range(3))
        tiles = fine
    joints = defaultdict(list)
    for j,tile in enumerate(tiles):
        for x,y in combinations(tile,2):
            joints[tuple(sorted((tuple(x),tuple(y))))].append(j)
    assert len(tiles)==64 and len(joints)==96 and all(len(x)==2 for x in joints.values())
    return len(joints)


def retain(store,key,value,bits,count):
    if key not in store or value<store[key][0]:
        store[key]=(value,bits,count)
    elif value==store[key][0]:
        _,w,c=store[key]
        store[key]=(value,min(w,bits),c+count)


def optimize(d,edges,bonds):
    # A subtree exports its population and the bits at its four extremal cells.
    # Higher-level contacts use only those cells. Store an optimal witness bitset.
    @lru_cache(None)
    def solve(level,offset):
        if level==0:
            return [(0,0,0,0,1),(1,15,0,1<<offset,1)]
        size=4**(level-1)
        dp={(0,0,0):(0,0,1)}
        for i in range(4):
            child=solve(level-1,offset+i*size)
            # A port at child j faces the matching port at child i.
            prev=[j for j in range(i) if
                  (offset+j*size+i*((size-1)//3),offset+i*size+j*((size-1)//3)) in edges]
            keep=sum(1<<(4*j+k) for j in range(i+1) for k in range(i+1,4))
            nxt={}
            for (s,outer,openbits),(value,old,count) in dp.items():
                for k,ports,v,word,ways in child:
                    score=value+v
                    for j in prev:
                        a=(openbits>>(4*j+i))&1
                        b=(ports>>j)&1
                        score += -(a*b) if bonds else (a^b)
                    key=(s+k,outer|(ports&(1<<i)),(openbits|(ports<<(4*i)))&keep)
                    retain(nxt,key,score,old|word,count*ways)
            dp=nxt
        return [(s,outer,v,w,c) for (s,outer,_),(v,w,c) in dp.items()]
    best={}
    for k,_,v,x,c in solve(d,0):
        retain(best,k,v,x,c)
    return [((-v if bonds else v),w,c) for _,(v,w,c) in sorted(best.items())]


def score(w,edges,bonds):
    if bonds:
        return sum((w>>i)&(w>>j)&1 for i,j in edges)
    return sum(((w>>i)^(w>>j))&1 for i,j in edges)


def check(d,edges,bonds):
    sol=optimize(d,edges,bonds)
    assert len(sol)==4**d+1
    for k,(v,w,count) in enumerate(sol):
        assert w.bit_count()==k and score(w,edges,bonds)==v
    if not bonds:
        assert [(v,c) for v,_,c in sol]==[(v,c) for v,_,c in sol[::-1]]
    if d<=2:
        brute=defaultdict(list)
        for w in range(1<<(4**d)):
            i=w.bit_count()
            brute[i].append(score(w,edges,bonds))
        for i,(v,w,c) in enumerate(sol):
            assert v==(max if bonds else min)(brute[i]) and c==brute[i].count(v)
    return sol


def invariant_modes(inside):
    # Clear denominators: twice the interior projector, three times the rotation
    # average, and four times the zero-sum projector within each terminal quartet.
    I64=np.eye(64,dtype=int)
    incidence=np.array([I64[i]-I64[j] for i,j in sorted(inside)])
    assert np.array_equal(incidence@incidence.T,2*np.eye(12,dtype=int))
    B=incidence.T@incidence
    rot=[0,2,3,1]
    perm=[16*rot[i]+4*rot[j]+rot[k] for i,j,k in product(range(4),repeat=3)]
    R=I64[perm]
    Q=I64+R+R@R
    D=4*I64-np.kron(np.eye(16,dtype=int),np.ones((4,4),dtype=int))
    assert np.array_equal(B@B,2*B) and np.array_equal(B@D,4*B)
    assert np.array_equal(R@B,B@R) and np.array_equal(R@D,D@R)
    # Both projectors below are scaled by 12.
    hidden=2*Q@B
    rest=Q@D-hidden
    for P,rank in [(hidden,4),(rest,12)]:
        assert np.array_equal(P.T,P) and np.array_equal(P@P,12*P)
        assert np.trace(P)==12*rank
    assert not (hidden@rest).any()
    return dict(unrestricted=int(np.trace(B)//2),invariant=int(np.trace(hidden)//12),
                remaining_invariant_fine=int(np.trace(rest)//12))


def draw(cells,edges,inside,results):
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon
    import matplotlib.colors as mc

    navy,teal,gold,slate='#152d45','#037568','#d96b15','#52677a'
    colors=[teal,'#5083c1','#a279a8','#418da3']
    fig=plt.figure(figsize=(12,8.7),facecolor='white')
    fig.text(.052,.94,'Can the exterior see every contact?',size=23,color=navy,weight='bold')
    fig.text(.052,.897,'TetB   /   Three recursive corner choices   /   One model cell per address',
             color=slate,size=12)
    up=-S[0]/np.sqrt(3)  # TetB hangs apex down; TetA is the one on top
    side=np.array([1.,-1.,0.])/np.sqrt(2)
    front=np.cross(up,side)
    r=.4
    side,front=side*np.cos(r)+front*np.sin(r),front*np.cos(r)-side*np.sin(r)
    v=-.19
    up,front=up*np.cos(v)-front*np.sin(v),front*np.cos(v)+up*np.sin(v)
    R=np.array([side,up,front]).T
    def panel(left,title,caption,below=False):
        ax=fig.add_axes([left,.515,.286,.30])
        ax.set(aspect='equal',xlim=(-1.83,1.83),ylim=(-1.93,1.39) if below else (-1.39,1.93))
        ax.axis('off')
        fig.text(left+.143,.842,title,ha='center',weight='bold',color=navy,size=12)
        fig.text(left+.143,.49,caption,ha='center',color=slate,size=10)
        return ax

    face=panel(.04,'01    One outer face','27 retained triangles on each face')
    xy=np.array([[0,1.66],[-1.61,-1.13],[1.61,-1.13]])
    face.add_patch(Polygon(xy,fill=False,ec=slate,lw=.75))
    for cell in cells:
        tri=cell[cell[:,3]==0,:3]
        if len(tri)==3:
            face.add_patch(Polygon(tri@xy/8,fc=colors[np.argmax(cell.min(axis=0))],ec='white',lw=.5))

    for depth,ax in [(1,panel(.356,'02    First chamber split','Four corners around an octahedral gap',True)),
                     (3,panel(.674,'03    Three chamber splits','64 cells and 12 interior junctions',True))]:
        data=geometry(depth)[0]@S@R/(2**depth)
        for i,j in combinations(range(4),2):
            xy=(S@R)[[i,j],:2]
            ax.plot(*xy.T,color=slate,lw=.7,alpha=.65)
        triangles=[]
        for j,t in enumerate(data):
            for ids in combinations(range(4),3):
                part=t[list(ids)]
                color=np.array(mc.to_rgb(colors[j//4**(depth-1)]))
                shade=[.15,.34,.01,.46][6-sum(ids)]
                triangles.append((part[:,2].mean(),part[:,:2],color*(1-shade)+shade))
        for _,tri,color in sorted(triangles,key=lambda x:x[0]):
            ax.add_patch(Polygon(tri,fc=color,ec='white',lw=.5,alpha=.87 if depth==1 else .77))
        if depth==3:
            pts=np.array([edges[e] for e in sorted(inside)])@S@R/8
            ax.scatter(*pts[:,:2].T,c=gold,edgecolors='white',s=34,linewidths=.9,zorder=8)
    fig.text(.052,.416,'Fewest occupied–empty contacts after complete rearrangement',
             size=14,weight='bold',color=navy)
    ax=fig.add_axes([.08,.163,.868,.209])
    for key,color,label in [('all_cut',teal,'All 126 contacts'),('outside_cut',gold,'114 exterior contacts')]:
        ys=np.array([r[key] for r in results])
        ax.plot(range(65),ys,lw=1.7,marker='o',markersize=3.2,color=color,label=label,
                ls='-' if key=='all_cut' else '--')
    for k in (4,16,32,48,60):
        ax.axvline(k,color=slate,lw=.6,alpha=.3)
        ax.annotate(str(k),(k,results[k]['all_cut']),xytext=(0,-18),textcoords='offset points',
                    ha='center',fontsize=10,weight='bold',color=navy)
    ax.set(xticks=range(0,65,8),yticks=range(0,10,2),ylim=(-.2,8.8),xlim=(-.5,64.5),
           ylabel='Contacts',xlabel='Occupied cells')
    ax.tick_params(length=0,pad=6,colors=slate)
    ax.spines[:].set_visible(False)
    ax.grid(axis='y',color='#e4ebee')
    ax.legend(ncol=2,loc='lower center',frameon=False,fontsize=9)
    fig.text(.05,.039,'The 12 orange dots mark junctions behind the outer faces. The graph counts interfaces in a model. It has no assumed energy scale.',
             color=slate,size=10)
    for ext in ('pdf','png'):
        fig.savefig(HERE/('chamber.'+ext),dpi=180)


def run():
    counts=[geometry(d)[-1] for d in range(1,5)]
    table(HERE/'geometry.csv',counts)
    for d in [1,2]:
        for bonds in [False,True]:
            check(d,geometry(d)[1],bonds)
    cells,edges,outside,_=geometry(3)
    inside=set(edges)-outside
    assert len({i for pair in inside for i in pair})==24
    assert all(sorted(edges[e])==[1,1,2,4] for e in inside)
    assert all(((2*np.array(edges[e])@S)%8).any() for e in inside)
    rows=[]
    for (a,b),pt in sorted(edges.items()):
        rows.append(dict(a=np.base_repr(a,4).zfill(3),b=np.base_repr(b,4).zfill(3),
                         interior=int((a,b) in inside),**{f'w{i}':v for i,v in enumerate(pt)}))
    table(HERE/'contacts.csv',rows)
    results=[dict(k=k) for k in range(65)]
    summary=dict(mesh_contacts=mesh(),junction_modes=invariant_modes(inside))
    # Same count and same exterior cut, distinct interior response.
    examples=[]
    for letters in ('013','023'):
        word=(1<<int('012',4))|(1<<int(letters,4))
        examples.append([score(word,g,False) for g in [outside,edges]])
    assert examples==[[6,6],[6,8]]
    summary['exterior_full_examples']=examples
    for bonds,kind in [(False,'cut'),(True,'bonds')]:
        for tag,graph in [('all',edges),('outside',outside)]:
            name=tag+'_'+kind
            sol=check(3,graph,bonds)
            for k,(value,bits,count) in enumerate(sol):
                results[k].update({name:value,name+'_prefix':score((1<<k)-1,graph,bonds),
                                   name+'_witness':format(bits,'016x'),name+'_ways':count})
            summary[name+'_prefix_misses']=[k for k,r in enumerate(results) if r[name]!=r[name+'_prefix']]
        summary[kind+'_differences']=[k for k,r in enumerate(results)
                                    if r['all_'+kind]!=r['outside_'+kind]]
    assert not summary['all_cut_prefix_misses'] and not summary['all_bonds_prefix_misses']
    assert [r['k'] for r in results if r['all_cut']==3]==[1,4,16,48,60,63]
    for k in (4,16):
        assert results[k]['all_cut_ways']==4
        assert results[k]['outside_cut']==3
    # Every minimizer at 16 consists of one whole first-level corner.
    for i in range(4):
        block=((1<<16)-1)<<(16*i)
        assert score(block,edges,False)==3 and score(block,edges,True)==30
        assert score(block,outside,True)==27
        corner=((1<<4)-1)<<(20*i)
        assert score(corner,edges,False)==3
    table(HERE/'packing.csv',results)
    (HERE/'results.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(counts,summary)
    if '--plot' in sys.argv:
        draw(cells,edges,inside,results)


if __name__=='__main__':
    run()
