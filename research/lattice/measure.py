"""Visual estimates manually transcribed from the two inline photographs. Pixels."""
import numpy as np
# Clockwise, starting at the top, with the interleaved six starting at top right.
flower1=np.array([[632,272],[793,351],[797,528],[645,618],[493,536],[480,362]])
outer1=np.array([[626,103],[935,263],[946,599],[654,781],[337,626],[329,279]])
flower2=np.array([[689,288],[915,407],[855,664],[566,789],[337,660],[410,407]])
outer2=np.array([[750,56],[1208,287],[1070,922],[518,1088],[62,795],[206,298]])
inter1=np.array([[805,155],[986,422],[821,724],[477,753],[285,456],[454,150]])
inter2=np.array([[975,165],[1150,542],[782,886],[282,918],[130,534],[478,178]])
v=np.c_[np.sin(np.arange(6)*np.pi/3),-np.cos(np.arange(6)*np.pi/3)]
def fit(world,pixels,projective=True):
    mat=[];rhs=[]
    for (x,y),(a,b) in zip(world,pixels):
        mat.extend([[x,y,1,0,0,0,-a*x,-a*y],[0,0,0,x,y,1,-b*x,-b*y]])
        rhs.extend([a,b])
    mat=np.array(mat)
    if not projective: mat[:,6:]=0
    return np.r_[np.linalg.lstsq(mat,rhs,rcond=None)[0],1].reshape(3,3)
def image(m,pts):
    u=np.c_[pts,np.ones(len(pts))]@m.T
    return u[:,:2]/u[:,2,None]
def metrics(m,p,label,target):
    w=image(np.linalg.inv(m),p)
    r=np.linalg.norm(w,axis=1)
    a=np.rad2deg(np.arctan2(w[:,0],-w[:,1]))-np.arange(6)*60
    a=(a+180)%360-180
    residual=np.linalg.norm(w-target,axis=1)
    print(label,'r',r.round(3),'mean',round(r.mean(),4),'angles',a.round(1),'rms',round(np.mean(residual**2)**.5,3))
if __name__=='__main__':
    for projective in [False,True]:
        for i,(w,p,extra) in enumerate([(flower1,outer1,inter1),(flower2,outer2,inter2)]):
            m=fit(v,w,projective)
            print(i+1,'projective',projective,'center',m[:2,2])
            metrics(m,w,'fit',v)
            metrics(m,p,'outer',2*v)
            if extra is not None:metrics(m,extra,'extra',v+np.roll(v,-1,axis=0))
