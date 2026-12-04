# Protocol: full tooth-pairing cycle, all 15 pairs (written 4 December 2026, before running)

Committed before any of these trials were run, so the analysis below cannot be fitted to the results.

## Why
REVIEW.md result 5: one turn of the larger gear can miss jams (m2-n1, 0.06 mm: 0/50 in one turn, 6/50 over the full
cycle). Result 3 tested marking error over one turn only. A gear pair returns to the same tooth pairing after
lcm(N1, N2) tooth engagements: 1 turn for c2-d1, e5-k1, k2-e6, e1-b3, n2-o1, g2-h1, h2-i1; 5 for f2-g1; 15 m2-n1;
19 b2-c1, b2-l1; 27 m3-e3; 32 d2-e2; 53 l2-m1, e4-f1 (turns of the larger gear).

## Design
- Solver: `exact_kernel.js`, straight flanks, loaded, delta = 0.02 mm, as in REVIEW.md.
- Random error 0.040; marking error 0, 0.5 and 1.0 deg (Edmunds' suspected range is 0.5-1.0); no eccentricity; G = 0.4.
- Seeds 20000-20299 (300 per pair), never used before. The same seed gives the same gear at all three marking levels,
  except for the marking itself.
- Horizon: one full cycle. A trial stops at its first jam; the turn at which it jammed is recorded.
- Every trial is saved (`results-full-cycle.jsonl`).

## Analysis, fixed in advance
1. Per pair and marking level: jams/300, exact Clopper-Pearson bounds. A pair **fails** the 1% rule if its one-sided
   lower bound at 0.05/15 (Bonferroni over 15 pairs) is above 1%, and **passes** if its upper bound at 0.05/15 is
   below 1%. Otherwise it is **undecided**. (300 trials can pass a pair only with 0 jams at 0.05 per pair, and cannot
   pass any at 0.05/15; that is accepted, and stated.)
2. Marking against none, per pair: exact McNemar on the paired trials, Bonferroni over 15 pairs, for 0.5 and 1.0 deg.
3. For long-cycle pairs: jams within the first turn of the larger gear against later in the cycle.
4. Nothing will be re-run with other settings to change a verdict. Any further run is reported as a separate analysis.

Known limits: delta 0.02 undercounts slightly; straight flanks only; random error 0.040 only; G = 0.4 only.
