"""Jam test: triangular-toothed gear pairs, after Szigety & Arenas (arXiv 2504.00327), built from open sources.

Geometry (theirs, sec. 3): tips at outer radius R, valleys at R - h, h = 1.1 mm for every gear; valleys sit
midway (in angle) between neighbouring tips. Centre distance C = R1 + R2 - h + G*h with G = 40%, their
optimum. Radii: Freeth et al. 2006 Supplementary Information (open), with R1/R2 = n1/n2 kept so the pair
shares one tooth spacing, as they do.

Errors (Edmunds 2011 / theirs):
  random      each tip angle moved by N(0, frac * 2pi/n)
  marking     tips moved by a once-around sine of amplitude A (degrees); spacing error, axis untouched
  eccentric   the gear turns about a point e mm from its tooth centre; e = A(rad) * R (their scaling,
              "2.5 deg -> ~4 mm at 10 cm"), or a fixed e in mm for every gear (my alternative)

Kinematics: gear 1 turns; gear 2 resists (a small load), so it sits at the least-turned position where no
tooth tip of either gear is inside the other gear's outline. Each step, the allowed positions of gear 2 form
intervals. JAM: the interval gear 2 was in vanishes (to keep turning, teeth would pass through each other).
DISENGAGE: the interval becomes a full tooth spacing wide or more (nothing holds gear 2). One trial = one
full turn of the larger gear, random starting angles, stopping at the first jam. Their criterion: a pair
fails if more than 1% of trials jam.

Run: python jam_test.py validate | split | scaling      (numpy only)
"""
import sys
import numpy as np

H = 1.1          # tooth height, mm
G = 0.40         # clearance as a fraction of h
STEPS_PER_TOOTH = 12
RNG = np.random.default_rng(6102026)

# Freeth 2006 SI, average outer radius to tips (mm); None where the gear is lost or not measured.
RADIUS = {"b2": 15.5, "b3": 8.6, "c1": 10.3, "c2": 11.3, "d1": 5.6, "d2": 31.6, "e1": 9.4, "e2": 7.8,
          "e3": 52.6, "e4": 50.2, "e5": 13.4, "e6": 13.9, "f1": 14.0, "f2": 8.3, "g1": 14.2, "g2": 4.9,
          "h1": 14.0, "h2": 3.9, "i1": 13.4, "k1": 13.5, "k2": 14.0, "l1": 9.1, "l2": 13.1, "m1": 24.5,
          "m2": 4.4, "o1": 13.3}
TEETH = {"b2": 64, "b3": 32, "c1": 38, "c2": 48, "d1": 24, "d2": 127, "e1": 32, "e2": 32, "e3": 223,
         "e4": 188, "e5": 50, "e6": 50, "f1": 53, "f2": 30, "g1": 54, "g2": 20, "h1": 60, "h2": 15,
         "i1": 60, "k1": 50, "k2": 50, "l1": 38, "l2": 53, "m1": 96, "m2": 15, "m3": 27, "n1": 53,
         "n2": 15, "o1": 60}
PAIRS = ["b2-c1", "c2-d1", "d2-e2", "e5-k1", "k2-e6", "e1-b3", "b2-l1", "l2-m1", "m3-e3", "e4-f1",
         "f2-g1", "m2-n1", "n2-o1", "g2-h1", "h2-i1"]


def pair_radii(pair):
    a, b = pair.split("-")
    na, nb = TEETH[a], TEETH[b]
    known = [(RADIUS[g], TEETH[g]) for g in (a, b) if RADIUS.get(g)]
    pitch = 2 * np.pi * sum(r for r, _ in known) / sum(n for _, n in known)
    return na, nb, na * pitch / (2 * np.pi), nb * pitch / (2 * np.pi)


class Gear:
    def __init__(self, n, R, frac, marking_deg, ecc_mm, rng):
        k = np.arange(n)
        sine = np.radians(marking_deg) * np.sin(2 * np.pi * k / n + rng.uniform(0, 2 * np.pi))
        self.tips = 2 * np.pi * k / n + rng.normal(0, frac * 2 * np.pi / n, n) + sine
        nxt = np.r_[self.tips[1:], self.tips[0] + 2 * np.pi]
        valleys = (self.tips + nxt) / 2
        ang = np.empty(2 * n); ang[0::2] = self.tips; ang[1::2] = valleys
        rad = np.empty(2 * n); rad[0::2] = R; rad[1::2] = R - H
        self.prof_ang, self.prof_rad = ang, rad              # outline, polar about the tooth centre
        self.R, self.n = R, n
        o = np.argsort(ang % (2*np.pi)); a = (ang % (2*np.pi))[o]; r = rad[o]
        self.pa = np.r_[a[-1]-2*np.pi, a, a[0]+2*np.pi]; self.pr = np.r_[r[-1], r, r[0]]
        phi = rng.uniform(0, 2 * np.pi)
        self.E = ecc_mm * np.array([np.cos(phi), np.sin(phi)])  # axis, in the gear's own frame
        self.tip_xy = R * np.c_[np.cos(self.tips), np.sin(self.tips)]

    def outline(self, psi):
        return np.interp(psi % (2*np.pi), self.pa, self.pr)

    def to_body(self, p, centre, theta):
        """World points p (..., 2) -> this gear's own frame, gear turned by theta about its axis."""
        c, s = np.cos(theta), np.sin(theta)
        q = p - centre
        x = c[..., None] * q[..., 0] + s[..., None] * q[..., 1] if np.ndim(theta) else c * q[..., 0] + s * q[..., 1]
        y = -s[..., None] * q[..., 0] + c[..., None] * q[..., 1] if np.ndim(theta) else -s * q[..., 0] + c * q[..., 1]
        return np.stack([x + self.E[0], y + self.E[1]], -1)

    def to_world(self, idx, centre, theta):
        """Tips idx, gear turned by theta (array ok) -> world (..., len(idx), 2)."""
        v = self.tip_xy[idx] - self.E
        c, s = np.cos(np.atleast_1d(theta))[:, None], np.sin(np.atleast_1d(theta))[:, None]
        return np.stack([c * v[:, 0] - s * v[:, 1] + centre[0], s * v[:, 0] + c * v[:, 1] + centre[1]], -1)


def clear(A, B, OA, OB, alpha, betas):
    """Bool per beta: no tip of A inside B and no tip of B inside A."""
    ok = np.ones(len(betas), bool)
    pa = A.to_world(np.arange(A.n), OA, alpha)[0]
    near = np.linalg.norm(pa - OB, axis=1) < B.R + np.linalg.norm(B.E) + 0.05
    if near.any():
        v = B.to_body(pa[near][None, :, :], OB, betas)                 # (nb, k, 2)
        ok &= (np.hypot(v[..., 0], v[..., 1]) >= B.outline(np.arctan2(v[..., 1], v[..., 0]))).all(1)
    pb = B.to_world(np.arange(B.n), OB, betas[len(betas) // 2])[0]
    cand = np.flatnonzero(np.linalg.norm(pb - OA, axis=1) < A.R + np.linalg.norm(A.E) + 1)
    if len(cand):
        wb = B.to_world(cand, OB, betas)                               # (nb, k, 2)
        v = A.to_body(wb, OA, alpha)
        ok &= (np.hypot(v[..., 0], v[..., 1]) >= A.outline(np.arctan2(v[..., 1], v[..., 0]))).all(1)
    return ok


def trial(pair, frac, marking_deg=0.0, ecc_deg=0.0, ecc_mm=None, rng=RNG, G=G, steps_per_tooth=STEPS_PER_TOOTH, pitch=None, full=True, jam_only_first=True):
    na, nb, Ra, Rb = pair_radii(pair)
    if pitch: Ra, Rb = na*pitch/(2*np.pi), nb*pitch/(2*np.pi)
    ea = ecc_mm if ecc_mm is not None else np.radians(ecc_deg) * Ra
    eb = ecc_mm if ecc_mm is not None else np.radians(ecc_deg) * Rb
    A = Gear(na, Ra, frac, marking_deg, ea, rng)
    B = Gear(nb, Rb, frac, marking_deg, eb, rng)
    OA, OB = np.zeros(2), np.array([Ra + Rb - H + G * H, 0.0])
    pb = 2 * np.pi / nb
    grid = np.linspace(0, -1.6 * pb, 481)                              # beta offsets searched each step
    # start: random angles, settle gear 2 into its allowed position
    alpha = rng.uniform(0, 2 * np.pi)
    beta0 = rng.uniform(0, 2 * np.pi)
    ok = clear(A, B, OA, OB, alpha, beta0 + grid)
    if not ok.any():
        return "jam", False
    beta = beta0 + grid[np.argmax(ok)]
    da = 2 * np.pi / na / steps_per_tooth
    steps = int(max(na, nb) / na * na * steps_per_tooth)              # one turn of the larger gear
    disengaged = False
    move = 3 * (na / nb) * da + 2 * (grid[0] - grid[1])               # largest continuous push per step
    sub = grid if full else grid[-grid <= move]
    for _ in range(steps):
        alpha += da
        ok = clear(A, B, OA, OB, alpha, beta + sub)
        i = np.argmax(ok)                                              # least-turned allowed position
        if not ok.any() or -grid[i] > move:
            return "jam", disengaged
        beta += grid[i]
        if not full: continue
        run = np.argmin(ok[i:]) if not ok[i:].all() else len(ok) - i   # width of the allowed interval
        if run * (grid[0] - grid[1]) >= pb:
            disengaged = True
    return "ok", disengaged


def _one(args):
    pair, seed, kw = args
    return trial(pair, rng=np.random.default_rng(seed), **kw)


def table(title, settings, pairs, trials):
    from multiprocessing import Pool
    print(f"\n{title}  ({trials} trials each; jams/disengagements; * = fails their 1% rule)")
    print("   setting".ljust(26) + "".join(p.rjust(9) for p in pairs))
    with Pool(6) as pool:
        for si, (label, kw) in enumerate(settings):
            jobs = [(p, 1000003 * si + 1009 * pi + t, kw) for pi, p in enumerate(pairs) for t in range(trials)]
            out = pool.map(_one, jobs, chunksize=4)
            cells = []
            for pi, p in enumerate(pairs):
                o = out[pi * trials:(pi + 1) * trials]
                j, d = sum(x == "jam" for x, _ in o), sum(y for _, y in o)
                cells.append((f"{j}/{d}" + ("*" if j > trials / 100 else "")).rjust(9))
            print("   " + label.ljust(23) + "".join(cells), flush=True)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "validate"
    if mode == "validate":   # their Table 4: random only
        table("Random error only (their Table 4)",
              [(f"random {f:.3f}", dict(frac=f)) for f in (0.0, 0.040, 0.050, 0.060)], PAIRS, 100)
    elif mode == "split":    # same 0.5 deg systematic, three ways
        pairs = ["b2-c1", "d2-e2", "l2-m1", "m3-e3", "e4-f1", "m2-n1"]
        table("0.5 deg systematic + random 0.040: how it's split",
              [("all marking", dict(frac=0.04, marking_deg=0.5)),
               ("50/50 (theirs)", dict(frac=0.04, marking_deg=0.25, ecc_deg=0.25)),
               ("all eccentric", dict(frac=0.04, ecc_deg=0.5)),
               ("1.0 deg all marking", dict(frac=0.04, marking_deg=1.0)),
               ("1.0 deg 50/50", dict(frac=0.04, marking_deg=0.5, ecc_deg=0.5))], pairs, 100)
    elif mode == "scaling":  # eccentricity in degrees (theirs) vs a fixed workshop error in mm
        pairs = ["b2-c1", "d2-e2", "l2-m1", "m3-e3", "e4-f1", "m2-n1"]
        table("Eccentricity: fixed degrees vs fixed millimetres (random 0.040)",
              [("0.25 deg (=0.06 mm @14mm)", dict(frac=0.04, ecc_deg=0.25)),
               ("0.06 mm every gear", dict(frac=0.04, ecc_mm=0.06)),
               ("0.5 deg", dict(frac=0.04, ecc_deg=0.5)),
               ("0.12 mm every gear", dict(frac=0.04, ecc_mm=0.12)),
               ("0.25 mm every gear", dict(frac=0.04, ecc_mm=0.25))], pairs, 100)
