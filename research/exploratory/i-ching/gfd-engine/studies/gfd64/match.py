from model import *
import sys
from pathlib import Path
def verify(directory):
    sys.path.insert(0,str(Path(directory).resolve()/'research/gravity/native-transfer'))
    import refine
    h=refine.mesh(1)[0].toarray()
    lookup={tuple(sorted(t)):p*4+j for p,tri in enumerate(refine.original()) for j,t in enumerate(refine.refine(tri,1))}
    # Our vertex unit is twice that in refine.py.
    assert len(lookup)==128
    order=[lookup[tuple(sorted(tuple(s*q//2 for q in x) for x in tri))] for s in (1,-1) for tri in tiles]+list(range(128,132))
    assert sorted(order)==list(range(132))
    ref=h[np.ix_(order,order)]
    print('Matrix differences',np.sum(ref!=full()),np.sum(ref[:128,:128]!=full()[:128,:128]))
    print(ref[0,-4:],full()[0,-4:])
    assert np.array_equal(ref,full())
if __name__=='__main__':verify(sys.argv[1])
