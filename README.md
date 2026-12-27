# Erdős problem #608 — exact pentagonal-edge minima p(n) for n=5..8, upper bounds to 12

**Finite partial result only.** The asymptotic form of #608 is already
disproved (below); this package does not re-prove that, claims no
asymptotic result, and is not prize-eligible. It tabulates exact finite
minima and explicit upper-bound witnesses.

## Problem and prior work (declared)

#608 asks, in Erdős's formulation, whether every n-vertex graph with
floor(n^2/4)+1 edges (one above the Mantel threshold) has at least
2n^2/9 edges each lying in a pentagon (a 5-cycle, not necessarily
induced). Grzesik–Hu–Volec (J. Combin. Theory B 137, 2019;
arXiv:1605.09055) disproved this: the minimum number of pentagonal
edges at the threshold is ((2+sqrt2)/16)n^2 + O(n^{15/8}) from below,
with a matching Füredi–Maleki four-part construction above, and for
large n the extremal graphs have that four-part form with part sizes
from an integer quadratic program; no single all-n closed formula is
asserted there. Erdős Problem a Day lists #608 as "Disproved (Lean)".
No Erdős Problem a Day submission and no Zenodo/DataCite December 2026
exact finite table was located in searches on 2026-12-26 (OEIS: no
matching sequence located by description, hence no b-file/Links match;
a negative search, not a priority proof).

## Result

Let p(n) be the minimum, over n-vertex graphs with exactly
floor(n^2/4)+1 edges, of the number of edges lying in a pentagon.
`data/p_table.csv` gives exact values with witnesses:

- p(5)=0, p(6)=9, p(7)=10, p(8)=14.

`data/upper_bounds.csv` gives explicit witnesses (local search,
heuristic; optimality NOT claimed) showing:

- p(9)<=18, p(10)<=24, p(11)<=30, p(12)<=35.

Exact p(9) was not closed: the MILP below did not finish n=9 within
the pilot budget (185 s, nice -n 10).

## Method

MILP (HiGHS via scipy.optimize.milp, nice -n 10; `code/compute_p.py`,
log `logs/compute_p.log`): edge variables x_e, pentagonal variables
y_e with y_e >= sum_{f in C} x_f - 4 for every 5-cycle C and e in C,
y_e <= x_e, sum x_e = floor(n^2/4)+1, minimize sum y_e. Symmetry
breaking: degrees nonincreasing and edge (0,1) present (relabel a
maximum-degree vertex and one neighbour). Optimality for n=8 rests on
HiGHS branch-and-bound (solver-trusted, declared); n<=7 is also
brute-forced below. Upper bounds: deterministic local search
(`code/upper_bounds.py`, seed 608+n, log `logs/upper_bounds.log`).

## Verification (adversarial)

`code/verify_p.py` (log `logs/verify_p.log`, PASS):
1. Brute force over all graphs with floor(n^2/4)+1 edges reproduces
   p(5)=0, p(6)=9, p(7)=10, independent of the MILP.
2. Every witness (exact and upper-bound) has the stated edge count and
   pentagonal-edge count recomputed from the definition.
3. Negative control (tampered p) is detected.

## Reproduce

    ./run.sh

## Disclosure

Author / submitter: David Balsa <davidbp87@gmail.com>. Publication
consent: yes. Produced with AI assistance, Muse (Meta) Spark 1.3.
David Balsa authorized this work and did not personally check the
mathematics. Not peer reviewed.

## Reviewer note (2026-12-27)

The Erdős Problem a Day reviewer confirmed our exact values and
reported that an exhaustive enumeration (nauty geng) also gives
p(9) = 15 and p(10) = 20, well below our upper bounds of 18 and 24,
and that the bounds for n = 11 and 12 are probably loose too. Those
two exact values are the reviewer's, cited here only: we have not
independently verified them (no nauty/geng available in our
environment), so our claimed results remain p(5..8) exact and
p(9)<=18, p(10)<=24, p(11)<=30, p(12)<=35 as above.
