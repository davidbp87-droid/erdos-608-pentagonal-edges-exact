#!/usr/bin/env python3
"""Exact p(n): min #pentagonal edges, n-vertex graphs with floor(n^2/4)+1 edges.
MILP (HiGHS): x_e edge present, y_e edge lies on a C5.
y_e >= sum_{f in C} x_f - 4 for every 5-cycle C and e in C; y_e <= x_e.
Symmetry breaking: degrees nonincreasing, edge (0,1) present (relabel a
max-degree vertex 0 and one of its neighbours 1; valid since edges>0).
Optimality is solver-trusted (declared in README)."""
import csv, itertools, sys, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

def solve(n, time_limit=600):
    edges=[(i,j) for i in range(n) for j in range(i+1,n)]
    ei={e:k for k,e in enumerate(edges)}; E=len(edges)
    cycles=[]
    for verts in itertools.combinations(range(n),5):
        for perm in itertools.permutations(verts[1:]):
            if perm[0]>perm[-1]: continue
            cyc=(verts[0],)+perm
            cycles.append([ei[tuple(sorted((cyc[i],cyc[(i+1)%5])))] for i in range(5)])
    nrows=len(cycles)*5+1+E+(n-1)
    A=lil_matrix((nrows,2*E),dtype=float); lb=np.full(nrows,-np.inf); ub=np.full(nrows,np.inf)
    r=0
    for ce in cycles:
        for e in ce:
            A[r,E+e]=1
            for f in ce: A[r,f]-=1
            lb[r]=-4; r+=1
    A[r,:E]=1; lb[r]=ub[r]=n*n//4+1; r+=1
    for e in range(E):
        A[r,E+e]=1; A[r,e]=-1; ub[r]=0; r+=1
    for v in range(n-1):
        for (i,j) in edges:
            if i==v or j==v: A[r,ei[(i,j)]]+=1
            if i==v+1 or j==v+1: A[r,ei[(i,j)]]-=1
        lb[r]=0; r+=1
    c=np.zeros(2*E); c[E:]=1
    lo=np.zeros(2*E); lo[ei[(0,1)]]=1; bounds=Bounds(lo,np.ones(2*E))
    t=time.time()
    res=milp(c,integrality=np.ones(2*E),bounds=bounds,
             constraints=LinearConstraint(A.tocsr(),lb,ub),
             options={'mip_rel_gap':0,'time_limit':time_limit,'disp':False})
    dt=time.time()-t
    print(f"n={n} status={res.status} obj={res.fun} time={dt:.1f}s msg={res.message}",flush=True)
    if res.x is None: return None
    if res.status!=0: print(f'n={n} incumbent only, optimality NOT claimed')
    G=[edges[i] for i in range(E) if res.x[i]>0.5]
    return dict(n=n,edges=n*n//4+1,p=int(round(res.fun)),
                witness=" ".join(f"{i}-{j}" for i,j in G),seconds=round(dt,1))

def main(ns, out="data/p_table.csv"):
    rows=[]
    for n in ns:
        row=solve(n)
        if row is None: print(f"n={n} NOT CLOSED, stopping"); break
        rows.append(row); print(row,flush=True)
        with open(out,"w",newline="") as f:
            wr=csv.DictWriter(f,fieldnames=list(rows[0].keys())); wr.writeheader(); wr.writerows(rows)

if __name__=="__main__":
    ns=[int(a) for a in sys.argv[1:]] or list(range(5,13))
    main(ns)
