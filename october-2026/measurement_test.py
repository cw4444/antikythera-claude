"""Measurement test: how much of Edmunds' (2011) "random gear error" could be the measuring?

Take PERFECT gears (no workshop error at all). Pick their tooth tips with a little 2D noise, as an eye
on a CT slice would, look at them from a slightly wrong centre and a ~10 degree tilted slice, then run
Edmunds' own reduction: fit regular teeth + a once-around sine (centring) + a twice-around sine (tilt),
and report the leftover scatter as a fraction of the tooth spacing. That number is what Edmunds called
the random fractional error. Anything it shows here came from the measuring, because the gears are perfect.

Assumption, the only one that sets the scale: every tooth is ~1.1 mm high and 60 degrees (equilateral),
so the tooth spacing along the rim is ~1.27 mm on every gear (Szigety & Arenas 2025's 1.1 mm; Edmunds
p. 312 on "teeth of approximately fixed linear size"). Gear radius then follows from the tooth count.

Gear list, tooth counts and teeth used: Edmunds 2011 Table 1, first row per gear. His measured value is
column 8 (s.d. in degrees after centring + tilt fits), converted to a fraction of the spacing.

Run: python measurement_test.py      (numpy only; ~1 min)
     python measurement_test.py seq  (the sequential fit instead)
"""
import numpy as np

PITCH_MM = 2 * 1.1 / np.sqrt(3)  # 1.27 mm: base of an equilateral tooth 1.1 mm high
CENTRE_SD_MM = 0.5               # visual centre estimate; fitted out anyway (Edmunds Fig. 2)
TILT_DEG = 10.0                  # "most gears showed an inclination of about 10 degrees"
TRIALS = 400
JOINT = True                     # True: centring + tilt fitted together (the method at its best).
                                 # False: one after the other, as Edmunds describes (p. 311). On a
                                 # partial arc the sequential fit leaves some tilt behind as "random".
RNG = np.random.default_rng(20261006)

# gear: (model tooth count, teeth used in fitting, Edmunds col-8 s.d. in degrees)
EDMUNDS = {
    "b2": (64, 58, 0.44), "b3": (32, 32, 0.49), "c1": (38, 26, 0.36), "c2": (48, 23, 0.86),
    "d1": (24, 9, 1.04), "d2": (127, 54, 0.27), "e1": (32, 32, 0.65), "e2": (32, 32, 0.46),
    "e3": (223, 40, 0.11), "e4": (188, 14, 0.11), "e5": (50, 16, 0.29), "e6": (50, 19, 0.38),
    "f1": (53, 24, 0.30), "f2": (30, 30, 0.64), "g1": (54, 18, 0.37), "g2": (20, 18, 0.55),
    "h1": (60, 11, 0.41), "h2": (15, 15, 1.03), "i1": (60, 30, 0.45), "k1": (50, 26, 0.71),
    "k2": (50, 15, 0.31), "l1": (38, 25, 0.56), "l2": (53, 31, 0.39), "m1": (96, 38, 0.30),
    # m2 (15 teeth, 4 used) left out: 4 points can't carry a 5-parameter fit.
}


def measured_fraction(n, m, pick_um, rng):
    """One perfect gear, measured Edmunds' way. Returns residual s.d. / tooth spacing."""
    r = n * PITCH_MM / (2 * np.pi)
    start = rng.uniform(0, 2 * np.pi)
    true = start + 2 * np.pi * np.arange(m) / n           # a contiguous run of m teeth
    xy = r * np.c_[np.cos(true), np.sin(true)]
    xy += rng.normal(0, pick_um / 1000, xy.shape)         # the eye picking each tip
    # tilted slice: foreshorten across a random axis
    ax = rng.uniform(0, np.pi)
    rot = np.array([[np.cos(ax), -np.sin(ax)], [np.sin(ax), np.cos(ax)]])
    xy = xy @ rot
    xy[:, 1] *= np.cos(np.radians(TILT_DEG))
    xy = xy @ rot.T
    xy -= rng.normal(0, CENTRE_SD_MM, 2)                   # measured from a guessed centre
    ang = np.unwrap(np.arctan2(xy[:, 1], xy[:, 0]))
    # Edmunds' reduction, step 1: regular teeth + once-around sine (centring)
    k = np.arange(m)
    nominal = 2 * np.pi * k / n
    th = ang - nominal
    A1 = np.c_[np.ones(m), np.sin(ang), np.cos(ang)]
    A2 = np.c_[np.sin(2 * ang), np.cos(2 * ang)]
    if JOINT:
        A = np.c_[A1, A2]
        return (th - A @ np.linalg.lstsq(A, th, rcond=None)[0]).std() / (2 * np.pi / n)
    res = th - A1 @ np.linalg.lstsq(A1, th, rcond=None)[0]
    # step 2: twice-around sine on the residuals (tilt)
    res = res - A2 @ np.linalg.lstsq(A2, res, rcond=None)[0]
    return res.std() / (2 * np.pi / n)


def median_fraction(n, m, pick_um):
    return np.median([measured_fraction(n, m, pick_um, RNG) for _ in range(TRIALS)])


def main():
    print(f"fit: {'joint (best case for the method)' if JOINT else 'sequential, as Edmunds describes'}")
    print(f"tooth spacing {PITCH_MM:.2f} mm; tilt {TILT_DEG:.0f} deg; centre guess s.d. {CENTRE_SD_MM} mm\n")

    # 1. Perfect gears, picking noise only: what 'random error' does the method report?
    print("1) Perfect gears. Fraction Edmunds' method reports, by tip-picking error (median of trials)")
    print("   gear  n    used   " + "  ".join(f"{s:>5d}um" for s in (25, 50, 75, 100)))
    for g in ("b2", "d2", "e3", "e4", "h2", "f2"):
        n, m, _ = EDMUNDS[g]
        row = "  ".join(f"{median_fraction(n, m, s):7.3f}" for s in (25, 50, 75, 100))
        print(f"   {g:4s} {n:4d} {m:4d}   {row}")

    # 2. Per gear: what picking error alone would reproduce Edmunds' number?
    print("\n2) Picking error that alone reproduces Edmunds' measured fraction, per gear")
    print("   gear  n    used  Edmunds frac  picking error that gives it")
    implied = []
    for g, (n, m, sd) in EDMUNDS.items():
        frac = sd / (360 / n)
        lo, hi = 1.0, 400.0                                  # bisect on microns
        for _ in range(18):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if median_fraction(n, m, mid) < frac else (lo, mid)
        implied.append((lo + hi) / 2)
        print(f"   {g:4s} {n:4d} {m:4d}   {frac:6.3f}        {implied[-1]:5.0f} um")
    implied = np.array(implied)
    print(f"\n   median {np.median(implied):.0f} um; middle half {np.percentile(implied, 25):.0f}"
          f"-{np.percentile(implied, 75):.0f} um; range {implied.min():.0f}-{implied.max():.0f} um")

    # 3. The 2025 jam limits, translated into picking error.
    print("\n3) Szigety & Arenas' random-error jam limits, as picking error on a full-ish arc (b2, 58 of 64)")
    for lim in (0.040, 0.045, 0.055):
        lo, hi = 1.0, 400.0
        for _ in range(18):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if median_fraction(64, 58, mid) < lim else (lo, mid)
        print(f"   fraction {lim:.3f}  =  {(lo + hi) / 2:4.0f} um of picking error")


if __name__ == "__main__":
    import sys
    JOINT = "seq" not in sys.argv[1:]
    main()
