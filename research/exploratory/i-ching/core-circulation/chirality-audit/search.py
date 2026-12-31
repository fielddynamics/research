from trial import *
if __name__=='__main__':
    from scipy.sparse.linalg import expm_multiply
    r=.4
    minus=H-I+r/(1-r)*(mask-I)
    plus=minus+r/(1-r)**2*proj
    lin=np.block([[minus*0,minus],[-plus,minus*0]])
    w,V=eig(lin)
    ix=np.where(w.real>.09)[0]
    print(w[ix],max(w.real))
    b=(V[:,ix]*np.exp(70j*w[ix].imag))@np.linalg.inv(V)[ix,:134]
    a=b[:134].real+1j*b[134:].real
    m=measure(a)
    for j in [*range(16),*range(128,134)]:print(j,round(m['rotating'][j],6),round(m['minJ'][j],7),round(m['maxJ'][j],7))
    data=[]
    for i in range(16):
        for j in range(i+1,16):
            v=(a[:,i]+a[:,j])/np.sqrt(2)
            k=measure(v[:,None])
            data.append((float(k['minJ'][0]),i,j))
    print(sorted(data,reverse=True)[:10])
    print('symmetries',np.linalg.norm(mirror@mirror-I),np.linalg.norm(mirror@rot@mirror-rot.T),np.linalg.norm(mirror@shell+shell))
