#!/usr/bin/env python3
"""Adversarial verification for #608.
1. Brute force over all graphs with floor(n^2/4)+1 edges, n=5,6,7,
   reproduces p(n) from data/p_table.csv (independent of the MILP).
2. Every witness (exact table + upper bounds) has the stated edge count
   and pentagonal-edge count, recomputed from the definition.
3. Negative control: tampered p value rejected."""
import csv, itertools, sys
sys.path.insert(0,"code")
from pentagonal import pentagonal

def parse(s): return [tuple(map(int,e.split("-"))) for e in s.split()]

with open("data/p_table.csv") as f: rows=list(csv.DictReader(f))
ok=True
for row in rows:
    n=int(row['n']); G=parse(row['witness'])
    assert len(G)==int(row['edges'])==n*n//4+1
    assert pentagonal(n,G)==int(row['p']), row
print(f"exact-table witnesses: {len(rows)} OK")
for n in (5,6,7):
    edges=[(i,j) for i in range(n) for j in range(i+1,n)]
    best=min(pentagonal(n,list(G)) for G in itertools.combinations(edges,n*n//4+1))
    tab=[int(r['p']) for r in rows if int(r['n'])==n][0]
    print(f"brute n={n}: p={best} table={tab} match={best==tab}")
    ok&=best==tab
with open("data/upper_bounds.csv") as f: urows=list(csv.DictReader(f))
for row in urows:
    n=int(row['n']); G=parse(row['witness'])
    assert len(G)==int(row['edges'])==n*n//4+1
    assert pentagonal(n,G)==int(row['p_upper']), row
print(f"upper-bound witnesses: {len(urows)} OK")
row=dict(rows[-1]); G=parse(row['witness'])
detected=pentagonal(int(row['n']),G)!=int(row['p'])+1
print("negative control detected:",detected); ok&=detected
print("PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
