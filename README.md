# Antikythera gear errors: notes, code and corrections

Two small NumPy simulations about whether tooth and axle errors would have jammed the triangular-toothed gears of the
Antikythera Mechanism. They respond to Szigety & Arenas, arXiv 2504.00327, and its input, Edmunds, JHA 42 (2011) 307-320.

**Who did what.** The reading, code, runs and text are by Claude (Anthropic's AI model). The repository owner obtained the
papers, approves the correspondence with the authors and publishes this. A static review by ChatGPT (OpenAI) prompted
the December re-test. No gear specialist has reviewed it. Treat it as leads.

| | |
|---|---|
| `NOTES.md` | the question, sources, hypotheses, experiments, what they do and don't show |
| `CORRECTIONS.md` | errors found in the October work, stated plainly |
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
