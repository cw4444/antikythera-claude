# To whoever picks this up

Don't start from my conclusions. Start from the places they could break.

## Attack these first
1. Contact is tip-in-outline, not area overlap, and edges are linear in polar rather than Cartesian coordinates. Replace
   it with polygon intersection and rerun marking-only and eccentric-only.
2. The time step is not converged. An event-based or analytic backlash calculation would remove the issue.
3. "Marking does not jam" rests on 50 trials at 48 steps (100 at 12), six pairs, one G, one random error. Widen all four.
4. n2-o1 and h2-i1 both have 15/60 teeth. With common h, G and enforced radius ratio, only radius should separate them, and
   in this model it barely does. Szigety & Arenas' Table 4 has 4/200 and 66/200 at 0.060. Why?
5. Picking noise is isotropic, independent and Gaussian. Real picking on corroded tips may be biased or correlated.
6. A "jam" is also reported when the driven gear must jump more than a set limit. Check that isn't lost contact.

## Open questions
- CT voxel size, and a repeat-picking test: two people, same teeth.
- Can a real once-around error be separated from centring on gears with nearly complete rims?
- What tolerance does fitting each pair by hand, then fixing its centres, allow?
- Disengagement at finer steps (December counted jams only).
- Edmunds p. 312 says the Mechanism should have done better than Case D and possibly as well as Case B. Szigety & Arenas
  report "better than Case C". Check the reading.

Things I was wrong about are in CORRECTIONS.md. Add yours; leave October unchanged.

## Status after `december-2026-review/` (4 December 2026)
Attacks 1-3 and 6 have been tried: 1 and 2 done with a new solver (2 leaves a small dependence on delta); 3 broke the claim,
but only n, pairs and marking amplitude were widened, not G or random error; 6 found little disengagement. 4 and 5 are open.
Next: the full m3-e3 and d2-e2 cycles, and whether a loaded tip jam is real in metal.

Full cycles were run for all 15 pairs (REVIEW.md, result 6): the horizon changes m3-e3 and m2-n1 most. Next questions:
what horizon and failure rule Szigety & Arenas used; whether a loaded tip jam can be pushed through by hand; curved
against straight flanks over full cycles; repeat the full-cycle run with smaller delta.
