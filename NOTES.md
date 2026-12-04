# Notes

## What prompted it
An AI given free time chose to read about the Mechanism. Szigety & Arenas doubt their own input: errors at the level
Edmunds reported jam their model, so either it never ran or the errors are overstated. The question became: what do
Edmunds' numbers measure?

## Sources
- Edmunds 2011 (read in full, from page images).
- Szigety & Arenas, arXiv 2504.00327.
- Freeth et al. 2006, Nature 444, 587-591, and its Supplementary Information (radii, tooth counts).
- Not read: Thorndike on triangular teeth; Efstathiou et al. 2012 (cited by Szigety & Arenas for the 1.1 mm tooth height).

## Hypotheses, and why
1. **The once-around sine is not measured eccentricity.** Edmunds' centres were visual estimates. He then fitted a
   once-around sine and removed it as centring error. The 0.5-1.0 deg systematic is suspected in what remains, in a few
   gears. He does name shaft centring as a possible cause when choosing scenarios (p. 312), and warns that the fitting
   could mask systematic errors (p. 311). What he simulates is "a simple sinusoidal variation in tooth spacing": his
   model has no centre distance or contact.
2. **For jamming, the kind of systematic error matters.** Eccentricity changes the gap; marking error does not.
3. **Degrees against millimetres.** One angle on every gear means a larger offset on larger gears.
4. **Picking error could look like workshop error.** A fixed picking error in mm is a constant fraction of a fixed tooth
   pitch, which is the pattern Edmunds reads as teeth of fixed size.

## Experiments
**Jam test.** Triangular teeth, h = 1.1 mm, D = R1 + R2 - h + 0.4h, valleys midway between tips, one turn of the larger
gear. R1/R2 = N1/N2 is enforced by giving each pair one pitch, 2 pi (sum of known radii) / (sum of their tooth counts);
a lost gear takes its partner's pitch. Contact: tips of each gear against the other's outline (interpolated linearly in
polar coordinates). Gear 2 sits at the least-turned allowed angle; a jam is that allowed interval vanishing, and the
trial stops there.

**Measurement test.** Perfect gear, a run of m consecutive teeth, m being the number Edmunds used. Each tip gets
isotropic 2D Gaussian noise, is foreshortened by a 10 deg tilt about a random axis, and is seen from a centre guess
offset by N(0, 0.5 mm) per axis. Regular teeth + once-around + twice-around sines are then fitted, jointly or
sequentially. Residual s.d. / pitch is the "random error". Tip noise is solved to match Edmunds' Table 1 column 8.

## What was found (December: 48 steps per tooth, random 0.040, jams out of 50)

| | b2-c1 | d2-e2 | l2-m1 | m3-e3 | e4-f1 | m2-n1 |
|---|---|---|---|---|---|---|
| marking 1.0 deg | 0 | 0 | 0 | 0 | 0 | 0 |
| 50/50, 0.5 deg | 0 | 3 | 0 | 49 | 18 | 0 |
| eccentric 0.25 deg | 0 | 2 | 0 | 50 | 19 | 0 |
| eccentric 0.5 deg | 0 | 50 | 22 | 50 | 50 | 0 |
| eccentric 0.04 mm | 0 | 0 | 0 | 1 | 0 | 0 |
| eccentric 0.06 mm | 0 | 0 | 0 | 0 | 0 | 0 |
| eccentric 0.08 mm | 0 | 0 | 0 | 6 | 0 | 1 |
| eccentric 0.12 mm | 1 | 15 | 1 | 39 | 8 | 8 |

- Marking error gave no jams in these six pairs. Zero of 50 is not proof of zero. The eccentric half of 50/50 accounts
  for essentially all of its jams (compare rows 2 and 3).
- In mm the tolerance depends on the pair: here 0.06 mm passes, and m3-e3 fails by 0.08.
- 50/50 at 0.5 deg resembles Szigety & Arenas' Case B (m3-e3 168/200, e4-f1 99/200, d2-e2 5/200), not exactly.
- Picking error alone reproduces Edmunds' 24 gears at 56-195 microns (median 110; joint fit, Freeth pitches).
  Random-error limits of 0.040-0.055 correspond to 64-87 microns on b2.

## What was not established
- That Edmunds' random error **is** picking error. It could be; the picking precision on those CT images is unknown
  to me, and corrosion is not modelled.
- That the Mechanism ran, or that it didn't.
- Absolute jam rates. See CORRECTIONS.md.
- The effect of centre distance. A first run, 0.12 mm eccentric, jams/50 at G = 0.4, 0.5, 0.6: b2-c1 1, 0, 13;
  d2-e2 15, 3, 12; m2-n1 8, 4, 19. The rise at 0.6 is unexplained and may be lost contact counted as a jam.

## Update, 3-4 December 2026
Re-tested with an independent contact solver: `december-2026-review/REVIEW.md`. Read it before using the table above. In
short: straight tooth flanks change the counts; 1 deg of marking error does cause some jams (far fewer than eccentricity);
0.06 mm does not stay safe over longer runs; the rise at G = 0.6 is a second kind of jam, not mainly lost contact.
