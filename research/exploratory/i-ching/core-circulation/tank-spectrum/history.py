from launch import *
for dt,tol in [(.02,2e-11),(.01,2e-12)]:
    m=test(.565,end=120,step=dt,tol=tol)
    np.savetxt('r565_'+str(dt)+'.csv',np.column_stack(list(m.values())),delimiter=',',header=','.join(m),comments='')
