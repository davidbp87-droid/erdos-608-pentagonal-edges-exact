#!/usr/bin/env python3
"""Explicit upper-bound witnesses for p(n), n=9..12, by deterministic
local search (edge swaps, seed 608+n). Heuristic search; only witnesses
and their exact pentagonal-edge counts are claimed (upper bounds),
never optimality."""
import csv, random, sys
sys.path.insert(0,"code")
from pentagonal import pentagonal

def search(n,iters=800,restarts=6,seed=608):
    rng=random.Random(seed+n)
    edges=[(i,j) for i in range(n) for j in range(i+1,n)]
    m=n*n//4+1; best=None
    for _ in range(restarts):
        G=set(rng.sample(edges,m)); cur=pentagonal(n,G)
        for _ in range(iters):
            out=rng.choice(tuple(G)); inn=rng.choice(edges)
            if inn in G: continue
            G2=(G-{out})|{inn}; val=pentagonal(n,G2)
            if val<=cur: G,cur=G2,val
        if best is None or cur<best[0]: best=(cur,sorted(G))
    return best

def main(out="data/upper_bounds.csv"):
    rows=[]
    for n in range(9,13):
        val,G=search(n)
        rows.append(dict(n=n,edges=n*n//4+1,p_upper=val,
                         witness=" ".join(f"{i}-{j}" for i,j in G)))
        print(rows[-1],flush=True)
        with open(out,"w",newline="") as f:
            wr=csv.DictWriter(f,fieldnames=list(rows[0].keys())); wr.writeheader(); wr.writerows(rows)
    with open(out,"w",newline="") as f:
        wr=csv.DictWriter(f,fieldnames=list(rows[0].keys())); wr.writeheader(); wr.writerows(rows)

if __name__=="__main__":
    main(sys.argv[1] if len(sys.argv)>1 else "data/upper_bounds.csv")
