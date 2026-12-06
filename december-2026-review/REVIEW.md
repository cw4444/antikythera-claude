# Review and re-test, 3-4 December 2026

ChatGPT (OpenAI) read commit 136e76e and wrote a static review: it ran no simulations. Claude (Anthropic) checked its
points against the code and wrote and ran everything here. No gear specialist has reviewed either. Scripts and raw
output are in this folder; October and December code and results are unchanged.

## The new solver
Same random gears as December (same seeds and generator). Instead of small time steps and an angle grid, one gear at a
time is turned up to its first analytic vertex-edge contact. There is no tunnelling through teeth. Two tooth shapes:
straight flanks ("straight"), and December's flanks, linear in polar coordinates, as 4-segment polylines ("curved").

- **Loaded**: gear 2 is kept within delta (0.02 mm unless stated) of its driving contact, as drag would hold it.
- **Mid**: gear 2 is put in the middle of its free play (delta = 0). Not a physical model; used as a diagnostic.
- **Jam**: free play falls below 0.0001 mm. **Disengaged**: free play reaches a full tooth pitch.

Controls: 4 error-free trials on each of 15 pairs all ran; separated gears all disengaged; zero clearance (G = 0) all jammed.

Remaining limits: still 2D, rigid, frictionless, one load direction, only tips at common height. Delta is a numerical
parameter: m2-n1, random 0.060, straight, jams/100 at delta 0.1, 0.05, 0.02, 0.01, 0.005 mm: 19, 26, 30, 31, 32. Counts
at 0.02 are slightly low; some small counts are more sensitive (m3-e3, random 0.040: 2/300 at 0.02, 7/300 at 0.005).

## Results (random error 0.040 unless stated)

**1. Tooth shape matters; the tip test matters less.** Curved flanks in the new solver nearly reproduce December
(jams/50; both loaded):

| | b2-c1 | d2-e2 | l2-m1 | m3-e3 | e4-f1 | m2-n1 |
|---|---|---|---|---|---|---|
| ecc 0.25 deg, December | 0 | 2 | 0 | 50 | 19 | 0 |
| ecc 0.25 deg, curved | 0 | 1 | 0 | 50 | 17 | 0 |
| ecc 0.25 deg, straight | 0 | 0 | 0 | 36 | 14 | 0 |
| 50/50 0.5 deg, straight | 0 | 0 | 0 | 37 | 12 | 0 |
| ecc 0.12 mm, December | 1 | 15 | 1 | 39 | 8 | 8 |
| ecc 0.12 mm, curved | 1 | 15 | 1 | 39 | 8 | 7 |
| ecc 0.12 mm, straight | 0 | 7 | 0 | 17 | 6 | 2 |

The curved flanks bulge outward. Straight teeth give fewer jams in these rows, but more at random 0.060 (m2-n1: 30
straight, 16 curved, per 100; December 17 at 48 steps, 20 at 96). Random static positions (27,328): December's tip test
passed 85 where the (8-segment) curved polygons overlapped, and blocked 13 where they did not (some may be polyline
approximation). Its candidate pruning never changed an answer.

**2. "Marking error gave no jams" does not survive.** Straight flanks, 300 trials per pair, all 15 pairs, same seeds with
and without marking error. Random only: 28/4500. With 1.0 deg marking: 55/4500; 38 trials newly jam, 11 stop jamming.
m3-e3 goes from 2 to 13 (exact McNemar p = 0.0034, uncorrected for 15 pairs). With the same test no other pair reaches
p < 0.05 (n2-o1 7 to 15, p = 0.057). Fresh seeds, 600 trials (jams at 0, 0.5, 1.0 deg): m3-e3 6, 13, 17; n2-o1 24, 24, 38.
At 0.5 deg the 300-trial runs show no clear effect (m3-e3 2 to 7, p = 0.06).

What does survive: marking is a far weaker cause of jams than eccentricity entered in degrees. 1.0 deg of marking jams
m3-e3 about 3-6% of the time; 0.25 deg of eccentricity, 72% (36/50). The eccentric half of 50/50 still
accounts for essentially all its jams. But at 1.0 deg, four pairs fail the 1% rule (result 3).

**3. Pair by pair (added 4 December).** The pooled 55/4500 (1.2%) hides the spread: 11 pairs have 0-1 jams, and four
carry 51 of the 55. Straight flanks, random 0.040, jams/300, with exact (Clopper-Pearson) bounds on the rate. "Lower,
15 pairs" is the one-sided lower bound at 0.05/15 (Bonferroni), so it holds for all 15 pairs at once:

| pair | random only | 95% lower | lower, 15 pairs | + 1.0 deg marking | 95% lower | lower, 15 pairs |
|---|---|---|---|---|---|---|
| m3-e3 | 2 (0.7%) | 0.12% | | 13 (4.3%) | 2.58% | **1.79%** |
| n2-o1 | 7 (2.3%) | 1.10% | 0.63% | 15 (5.0%) | 3.11% | **2.22%** |
| h2-i1 | 10 (3.3%) | 1.82% | **1.18%** | 15 (5.0%) | 3.11% | **2.22%** |
| m2-n1 | 5 (1.7%) | 0.66% | 0.33% | 8 (2.7%) | 1.33% | 0.81% |
| other 11 | 0-1 each | | | 0-1 each | | |

Lower bounds are only filled in where they could be relevant. With 0 jams in 300, the 95% upper bound is 0.99%, so pairs with no
jams pass the 1% rule at this n; with 1 it is 1.57%, so those pairs are not shown to pass.

Read with care: with random error alone, h2-i1 already exceeds 1% (and n2-o1 does unless the 15-pair adjustment is applied),
so those failures are not caused by marking error. Delta = 0.02 mm undercounts slightly (section above), and these are one
turn of the larger gear, which result 5 shows is too short. The small 15-tooth pinions (m2, n2, h2) and m3-e3 are where
the trouble is. Their 1% rule is applied to 200 trials.

**4. Clearance puzzle: two kinds of jam.** Eccentricity 0.12 mm, straight, jams/100, loaded (mid):

| G | 0.35 | 0.40 | 0.45 | 0.50 | 0.55 | 0.60 |
|---|---|---|---|---|---|---|
| b2-c1 | 14 (14) | 2 (1) | 1 (0) | 5 (0) | 18 (0) | 40 (0) |
| d2-e2 | 51 (51) | 8 (8) | 3 (0) | 10 (0) | 22 (0) | 40 (0) |
| m2-n1 | 8 (6) | 7 (0) | 15 (0) | 27 (0) | 42 (0) | 47 (0) |

Low clearance wedges the gears wherever gear 2 sits. High clearance jams only when gear 2 rests against its driver; in the
middle of its free play it does not jam. The likely reading is a late tooth meeting the next tooth's tip, not directly
observed. It is not mainly disengagement: 2/100 loaded (1/100 mid) at m2-n1, G = 0.6, none elsewhere. So December's guess
of "lost contact counted as a jam" is not supported. The best clearance here is near 0.45 for b2-c1 and d2-e2, and
about 0.35-0.40 for m2-n1.

Not settled: whether such a jam is real in metal, where shock, friction, rounding and hand force decide.

**5. One turn of the larger gear is too short a test.** Eccentricity 0.06 mm, jams/50: m2-n1 0 at one turn, 6 over its
full 15-fold tooth-pairing cycle; m3-e3 0, then 3 at 5 turns (full cycle is 27; not run); b2-c1 0 and 0 over 19. December's
"0.06 mm passes" is therefore withdrawn as a statement about long running. One turn was December's choice of horizon.

**6. Full tooth-pairing cycle, all 15 pairs (pre-registered; added 4 December).** Protocol, scripts and analysis were
committed before the run (`PROTOCOL-full-cycle.md`, commit e445b4f). Fresh seeds 20000-20299, straight flanks, loaded,
delta 0.02 mm, random 0.040, G = 0.4, no eccentricity. Jams/300 at 0, 0.5 and 1.0 deg of marking. The verdict follows the
protocol: FAIL if the lower bound at 0.05/15 is above 1%, pass if the upper bound is below 1% (impossible at n = 300).

| pair | cycle (turns) | 0 deg | 0.5 deg | 1.0 deg | verdict at 0 / 0.5 / 1.0 | 1.0 vs 0: new/lost, p (x15) |
|---|---|---|---|---|---|---|
| m3-e3 | 27 | 57 | 67 | 100 | FAIL / FAIL / FAIL | 60/17, 1.3e-5 |
| m2-n1 | 15 | 64 | 65 | 69 | FAIL / FAIL / FAIL | 17/12, 1 |
| l2-m1 | 53 | 5 | 7 | 23 | undecided / undecided / FAIL | 19/1, 0.0006 |
| h2-i1 | 1 | 7 | 7 | 15 | undecided / undecided / FAIL | 12/4, 1 |
| n2-o1 | 1 | 4 | 7 | 13 | undecided / undecided / FAIL | 12/3, 0.53 |
| e4-f1 | 53 | 1 | 2 | 6 | undecided | 5/0, 0.94 |
| g2-h1 | 1 | 5 | 6 | 3 | undecided | |
| f2-g1 | 5 | 3 | 2 | 3 | undecided | |
| b2-c1, b2-l1 | 19 | 1 | 1 | 1 | undecided | |
| d2-e2 | 32 | 0 | 0 | 0 | undecided | |
| c2-d1, k2-e6, e5-k1, e1-b3 | 1 | 0 | 0 | 0 | undecided | |

Full output: `results-full-cycle-analysis.txt`; every trial: `results-full-cycle.jsonl`. No other outcome than ok or jam
occurred (no disengagements).

The x15 correction covers one marking level (or one contrast) at a time, not the whole experiment at once. Undecided is
not a pass, and a non-significant contrast does not show that marking has no effect. ChatGPT's audit
(`INDEPENDENT-STATISTICAL-REVIEW-CHATGPT-2026-12-06.md`) checked the raw data and recomputed every number here. Its
stricter, post-hoc checks (correcting across 30 contrasts, or 45 or 90 bounds) change no verdict and leave both
significant pairs significant.

What it shows:
- **For m3-e3 and m2-n1, the horizon matters more than marking error** (a description of these pairs, not a general
  ranking). With random error alone, m3-e3 jams in 57/300 (19%) and m2-n1 in
  64/300 (21%) over their full cycles. In the first turn, only 3 and 9: consistent with the one-turn runs (2/300 and
  5/300 with other seeds). Median jam at turn 9.6 for m3-e3, 3.0 for m2-n1. For l2-m1 the five jams came at turns 7-33.
- **Marking error adds jams in some pairs.** 1.0 deg against none: m3-e3 (60 new, 17 lost, p = 1.3e-5 after x15) and
  l2-m1 (19 new, 1 lost, p = 0.0006). Elsewhere no significant change after the correction. 0.5 deg changes no pair significantly.
- **No pair can pass at n = 300**: an upper bound below 1% at 0.05/15 needs 568 jam-free trials (corrected 6 December;
  this first said "about 830", which was wrong; found by ChatGPT's audit, see CORRECTIONS.md). Zero in 300 here
  for c2-d1, d2-e2, e5-k1, k2-e6, e1-b3 at all three levels.

Interpretation, with care. Each trial is one virtually manufactured pair. A fixed random error of 0.040 means that some
tooth pairings are bad, and a long enough run meets them. If Szigety & Arenas' 0.040 limit was set on runs shorter
than a full cycle, it may be too generous for m3-e3 and m2-n1. I have not checked their horizon, and this is still a 2D,
rigid, loaded model: a hand-cranked mechanism might push through, or back off from, a tip jam. Their 1% rule may also
not be meant per full cycle.

## ChatGPT's points

| Point | Verdict |
|---|---|
| 0/50 bounds the rate only below 5.8% | Correct. NOTES.md already said 0/50 is not proof; it did say 0.06 mm "passes" |
| Tip test is incomplete | Correct, but a small effect here (result 1) |
| Polar flanks are not straight | Correct and important (result 1) |
| Pruning margin unproven | Correct as stated; no case found (27,328 positions) |
| Driver and follower resolution coupled | Correct; avoided by the new solver |
| December could not see disengagement | Correct (`full=False`); rare when checked (result 4) |
| A jump-limit stop is not proof of a jam | Right to ask. With curved flanks the new solver gives nearly the same counts in result 1's rows |
| One turn is not a full tooth cycle | Correct and important (result 5) |
| Equal-pitch n2-o1 / h2-i1 runs must match | Correct; the two pairs are identical in that model |
| Marking result may be a detector artefact | Partly: the conclusion weakened, the contrast with eccentricity held |

It did not raise the dependence on where gear 2 sits in its backlash, which turned out to matter greatly: m2-n1 at random
0.060, 1/100 mid against 30/100 loaded.

## Not done
n2-o1 against h2-i1 is still unexplained: 39 and 37/100 here at 0.060, against 4/200 and 66/200 in Table 4. Not run: curved flanks for results 2, 4 and 5, marking above 1.0 deg, delta below 0.005, the picking hypothesis.
No multiplicity-adjusted confirmation was pre-registered, so treat result 2's p-values as exploratory.

## Files
`exact_kernel.js` (solver, Node 22), `exact.py` (gear set-up, NumPy prototype), `driver.py`, `run_r2.py`, `run_r3.py` (need SciPy) and
their `results-r2.txt`, `results-r3.txt`. `run_r1.py` was stopped part-way; `results-r1-partial.txt` is what it printed.
