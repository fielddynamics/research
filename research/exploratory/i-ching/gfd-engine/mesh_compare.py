"""Match deeper mesh entries to Study 19 by triangle vertices, not ordering."""
from pathlib import Path
import sys
from child_depth import mesh
from lineage import check


def compare(root):
    sys.path.insert(0,str(root/'research/gravity/native-transfer'))
    import refine
    for d in range(1,6):
        n = 2**d
        matrix, geometry = mesh(d)
        ref = refine.mesh(d)[0]
        order = {}
        for i,primary in enumerate(refine.original()):
            for j,tri in enumerate(refine.refine(primary,d)):
                key = tuple(sorted(tuple(2*a for a in pt) for pt in tri))
                order[key] = i*n*n+j
        take = [order[tri] for tri in geometry]+list(range(len(geometry),len(geometry)+4))
        assert len(set(take)) == len(take) == ref.shape[0]
        assert (matrix - n*ref[take,:][:,take]).nnz == 0
        print('PASS Study 19 mesh',d,ref.shape[0],'sites, exact after geometric reordering')
    check(5)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    compare(Path(sys.argv[1]).resolve())
