"""Pentagonal-edge count from the definition (5-cycles enumerated once, cached)."""
import itertools
_cache={}
def cycles(n):
    if n not in _cache:
        cs=[]
        for verts in itertools.combinations(range(n),5):
            for perm in itertools.permutations(verts[1:]):
                if perm[0]>perm[-1]: continue
                cyc=(verts[0],)+perm
                cs.append(tuple(tuple(sorted((cyc[i],cyc[(i+1)%5]))) for i in range(5)))
        _cache[n]=cs
    return _cache[n]
def pentagonal(n,G):
    Gs=set(G); pent=set()
    for ce in cycles(n):
        if all(e in Gs for e in ce): pent.update(ce)
    return len(pent)
