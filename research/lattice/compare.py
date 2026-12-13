"""Compare two geometric constructions on the same six approximate markers."""
import numpy as np
from measure import flower1,flower2,outer1,outer2,inter1,inter2,v,fit,image
import csv
sets=[(flower1,outer1,inter1),(flower2,outer2,inter2)]
offset=v+np.roll(v,-1,axis=0)
circle=offset*2/np.sqrt(3)
def geometry(points,perspective=False):
    inside,primary,extra=points
    m=fit(v,inside,perspective)
    a,b,c=[image(np.linalg.inv(m),z) for z in points]
    return a,b,c

def rms(p,q):
    return np.sqrt(np.mean(np.sum((p-q)**2,axis=1)))

def report():
    rows=[]
    for i,points in enumerate(sets):
        for proj in [False,True]:
            a,b,c=geometry(points,proj)
            print('photograph',i+1,'projective' if proj else 'affine')
            print('median primary / intermediate',*np.round([np.median(np.linalg.norm(p,axis=1)) for p in (b,c)],3))
            print('RMS inner, primary, intermediate lattice, intermediate circle',
                  *np.round([rms(a,v),rms(b,2*v),rms(c,offset),rms(c,circle)],3))
            if not proj:
                for tag,src,q in zip(['inner','main','between'],points,[a,b,c]):
                    for j,((x,y),(u,w)) in enumerate(zip(src,q)):
                        rows.append([i+1,tag,j,x,y,round(u,4),round(w,4),round(np.hypot(u,w),4)])
        # The winner should not depend on which single intermediate point is retained or excluded.
        for proj in (False,True):
            _,_,c=geometry(points,proj)
            for j in range(6):
                ix=np.arange(6)!=j
                assert (rms(c[ix],offset[ix])<rms(c[ix],circle[ix]))==bool(i)
        # Sensitivity illustration, not confidence limits. Refit 1000 perturbed sets.
        rng=np.random.default_rng(87)
        counts=[]
        for noise in (5,10,15):
            won=0
            for _ in range(1000):
                _,_,c=geometry([p+rng.uniform(-noise,noise,p.shape) for p in points])
                won+=int((rms(c,offset)<rms(c,circle))==bool(i))
            counts.append(won)
        print('same winner with +/- 5,10,15 pixel jitter per coordinate (out of 1000)',counts)
    with open('landmarks.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['photo','group','sector','approx_px','approx_py','norm_x','norm_y','norm_radius'])
        w.writerows(rows)
if __name__=='__main__':report()
