from probe import *
import json,subprocess
from classical36 import root
from numpy.linalg import norm
swap=I[:,np.r_[64:128,0:64,131:134,128:131]]
Podd=(I-swap)/2
Peven=I-Podd
js="""const e=require('./core31').launch(6,5,1,'corner');console.log(JSON.stringify(e.interfaces))"""
B=np.zeros((4,134,134))
for i,L in enumerate(json.loads(subprocess.check_output(['node','-e',js],cwd=root))):
 for a,b,w in L: B[i,b%134,a]=w
def describe(y):
 print('total odd Rodd R-even oddcore evencore drive odd drive even',np.round([norm(y),norm(Podd@y),norm(M@Podd@y),norm(M@Peven@y),norm((Podd@y)[128:]),norm((Peven@y)[128:]),norm((Podd@H@y)[128:]),norm((Peven@H@y)[128:])],6))
for v in [shell, I[6],I[6]+I[70],I[1],I[0]]:
 print('v')
 for j in [0,1,2,3]:describe(B[j]@v)
 print('return')
 describe(sum(x.T@x for x in B)@v)
 print('all together')
 describe(sum(B)@v)
print('comm',norm(swap@sum(x.T@x for x in B)-sum(x.T@x for x in B)@swap))
print('rank',np.linalg.matrix_rank(M@Podd@sum(x.T@x for x in B)@Peven@M))
print('rank core',np.linalg.matrix_rank((Podd@H@sum(x.T@x for x in B)@Peven@M)[128:]))
