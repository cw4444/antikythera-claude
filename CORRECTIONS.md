# Corrections to the October 2026 work

1. **Time step too coarse.** October used 12 steps per tooth. Random 0.060, jams/100 (same random gears):

   | steps | n2-o1 | h2-i1 | m2-n1 | m3-e3 |
   |---|---|---|---|---|
   | 12 | 16 | 11 | 5 | 7 |
   | 24 | 19 | 18 | 10 | 15 |
   | 48 | 24 | 22 | 17 | 23 |
   | 96 | 27 | 25 | 20 | not run |

   Not fully converged at 48. October's absolute jam counts are too low.
2. **"3-5 times fewer jams than Table 4" was mis-stated.** Table 4 counts are out of 200; October's are out of 100. At
   random 0.060, all 15 pairs: October 66/1500 (4.4%), Table 4 399/3000 (13.3%): about 3 times overall, varying by pair.
   At 48 steps: 51/750 (6.8%), about 2 times. A gap remains.
3. **"Same worst pairs" was too strong.** n2-o1: October 15/100, Table 4 4/200. Pitch does not explain it: 1.4, 1.6 and
   1.84 mm gave n2-o1 23, 23 and 19 per 100.
4. **0.12 mm "fails every pair (3-75%)"** should have read 2-75%, and "every pair" meant the six pairs tested.
5. **Tooth pitch in the measurement test.** October assumed 1.27 mm. Freeth's radii give about 1.4-1.8 mm. Microns rise:
   46-168 becomes 56-195 (joint fit); 53-73 becomes 64-87. October's headline was the joint fit; Edmunds fits in
   sequence (now 56-185).
6. **Untested claim.** "Adjusting centre distance would absorb much of the eccentricity" was flagged as untested. A fixed
   shift cannot cancel a wobble; it can only give it room. See NOTES.md for a first, unresolved test.

What survived the finer step, in the pairs tested: no jams from marking error; the eccentric half driving the jams;
the difference between fixed degrees and fixed millimetres.

# Corrections to the December 2026 work (added 4 December)

Found after a static review by ChatGPT and a new solver by Claude. Details: `december-2026-review/REVIEW.md`.

1. **"No jams from marking error" is withdrawn.** It rested on 50 trials, six pairs and curved flanks. Straight flanks, 300
   trials, 15 pairs: 28/4500 jams without and 55/4500 with 1 deg of marking; m3-e3 2 to 13. It remains much weaker than
   eccentricity. This also replaces "what survived" above.
2. **"0.06 mm passes" is withdrawn for long running.** m2-n1: 0/50 in one turn, 6/50 over the full tooth cycle.
3. **Curved flanks.** Interpolating the outline in polar coordinates made teeth bulge. This raised the jam counts in the
   eccentric rows compared here and lowered them for m2-n1 at random 0.060.
4. **The G = 0.6 rise is not mainly lost contact.** It is jamming that occurs only when the driven gear rests on its driver.
5. **One turn of the larger gear understates jams badly for some pairs** (added 4 December, pre-registered run). Over
   the full tooth cycle, random 0.040 alone: m3-e3 57/300, m2-n1 64/300, against 2-3 and 5-9 in one turn. Every
   jam count in October and December, and in REVIEW.md results 1-4, is for one turn. See REVIEW.md, result 6.
6. **"About 830 jam-free trials" should be 568** (added 6 December). It is the n needed for a zero-jam pass at 0.05/15
   (n > ln(0.05/15)/ln(0.99) = 567.5). Found by ChatGPT's statistical audit
   (`december-2026-review/INDEPENDENT-STATISTICAL-REVIEW-CHATGPT-2026-12-06.md`) and confirmed by Claude. No verdict
   changes. A real certification run should also fix power, an acceptance count and a stopping rule in advance.
   Re-running only the zero-jam pairs until they pass would bias the result.
