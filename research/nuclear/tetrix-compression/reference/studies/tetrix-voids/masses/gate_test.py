"""Test a circular detector in an equilateral gate on Test 86's primary stencils."""
import csv
from pathlib import Path
import numpy as np
from math import pi,sqrt
from scipy.integrate import quad
from scipy.optimize import linprog
root=Path(__file__).resolve().parent
def read(name):
    with (root/(name+'.csv')).open() as file:return list(csv.DictReader(file))
def save(name,rows):
    with (root/(name+'.csv')).open('w',newline='') as file:
        out=csv.DictWriter(file,fieldnames=list(rows[0]))
        out.writeheader();out.writerows(rows)
def disk(f,r=1/3):
    # Gate height one, fixed centroid, fill from base upward.
    t=1-np.sqrt(1-np.clip(f,0,1))
    d=np.clip((t-1/3)/r,-1,1)
    return (np.arccos(-d)+d*np.sqrt(1-d*d))/pi

edges=np.array([0,1,4,10,14,25,41,63,92])
def fit(x,y):
    x=np.atleast_2d(x).reshape(len(y),-1)
    o=linprog(-y,A_eq=x.T,b_eq=np.zeros(x.shape[1]),bounds=(-1,1),method='highs')
    assert o.success
    w=-o.eqlin.marginals
    assert np.isclose(np.abs(y-x@w).sum(),-o.fun,atol=1e-6)
    return w

