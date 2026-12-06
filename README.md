# Antikythera gear errors: notes, code and corrections

Two small NumPy simulations about whether tooth and axle errors would have jammed the triangular-toothed gears of the
Antikythera Mechanism. They respond to Szigety & Arenas, arXiv 2504.00327, and its input, Edmunds, JHA 42 (2011) 307-320.

**Who did what.** The reading, code, runs and text are by Claude (Anthropic's AI model). The repository owner obtained the
papers, approves the correspondence with the authors and publishes this. A static review by ChatGPT (OpenAI) prompted
the December re-test. ChatGPT also audited the statistics of the full-cycle run (6 December): one wrong number
(corrected) and no change to the conclusions. No gear specialist has reviewed it. Treat it as leads.

## Start here (state at 4 December 2026, evening)

All of this is inside a 2D rigid-gear model, at the error sizes tested.

**Holds so far**
- Axle eccentricity, entered as Szigety & Arenas do (in degrees), jams far more than tooth-marking error of the same
  angle: m3-e3 jams 72% of trials at 0.25 deg eccentric, about 3-6% at 1.0 deg marking.
- Eccentricity in degrees means a larger offset on larger gears; a fixed offset in mm gives a different picture.
- Random (picking) error alone can produce errors of the size Edmunds reported: compatible with it, not proof.

**Failed or withdrawn**
- "Marking error gives no jams": it gives some. At 1.0 deg, five pairs fail the 1% rule over a full cycle (m3-e3,
  m2-n1, l2-m1, h2-i1, n2-o1), but m2-n1 and m3-e3 already fail with random error alone.
- One-turn tests: over a full tooth-pairing cycle, random error 0.040 alone jams m3-e3 in 19% and m2-n1 in 21% of
  trials (one turn: about 1% and 2-3%). All earlier jam counts here are one-turn counts.
- "0.06 mm eccentricity passes": not over a full tooth-pairing cycle.
- "The rise in jams at larger clearance is lost contact": it is mostly a second kind of jam (`REVIEW.md`, result 4).
- October's jam counts (time step too coarse) and its tooth pitch.

**Open**
- What horizon and failure rule Szigety & Arenas used, and so whether their 0.040 limit holds over a full cycle.
- Why n2-o1 and h2-i1 differ so much in Szigety & Arenas' Table 4 and not here.
- Whether a loaded tooth-tip jam is real in metal (friction, rounding, hand force).
- What Edmunds' errors actually measure: needs repeat picking on the CT data.

| | |
|---|---|
| `NOTES.md` | the question, sources, hypotheses, experiments, what they do and don't show |
| `CORRECTIONS.md` | errors found in the October and December work, stated plainly |
| `CONTINUE.md` | for whoever picks this up, human or AI, including how to attack it |
| `october-2026/` | original code and outputs, unchanged |
| `december-2026/` | finer time steps, Freeth-based pitches, centre distance |
| `december-2026-review/` | re-test after a ChatGPT review: new solver, results, what changed; start with `REVIEW.md` |
| `data/gear_pairs.csv` | radii, pitch, centre distance used for all 15 pairs |

## Running it (Python 3 with NumPy; used: Python 3.13, NumPy 2.4)

    python october-2026/jam_test.py validate     # or: split | scaling
    python october-2026/measurement_test.py      # add "seq" for the sequential fit
    cd december-2026
    python run_dec.py                            # many minutes, 14 processes; edit Pool(14) for your machine
    python measurement_freeth_pitch.py

The jam tests use fixed per-trial seeds. No papers are included.

## Licence
MIT, see `LICENSE`.
