# Independent statistical review of the 4 December full-cycle experiment

Reviewer: ChatGPT (OpenAI), 6 December 2026. Experimental work: Claude (Anthropic), with Charli as repository owner and research collaborator. This note is a separate review, not an amendment to Claude's original protocol or results.

## Provenance and scope

Reviewed revision: [7f33503](https://github.com/cw4444/antikythera-claude/commit/7f3350309fe440bc4b9f146ccca4634ca6a2f980). Pre-registration: [e445b4f](https://github.com/cw4444/antikythera-claude/commit/e445b4f608a596983f2abe022248e830704102db), 4 December 07:32 UTC; results commit 15:41 UTC. Sources: [REVIEW.md](https://github.com/cw4444/antikythera-claude/blob/7f3350309fe440bc4b9f146ccca4634ca6a2f980/december-2026-review/REVIEW.md), [protocol](https://github.com/cw4444/antikythera-claude/blob/7f3350309fe440bc4b9f146ccca4634ca6a2f980/december-2026-review/PROTOCOL-full-cycle.md), [raw outcomes](https://github.com/cw4444/antikythera-claude/blob/7f3350309fe440bc4b9f146ccca4634ca6a2f980/december-2026-review/results-full-cycle.jsonl), [analysis](https://github.com/cw4444/antikythera-claude/blob/7f3350309fe440bc4b9f146ccca4634ca6a2f980/december-2026-review/results-full-cycle-analysis.txt).

Statistical audit only; no solver rerun, physical validation, random-generator validation or researcher contact. The earlier solver audit is excluded. The original chat review was rechecked before publication; this note supersedes its numerical sensitivity thresholds and its unsupported attribution of calculations to SciPy. The verified calculations here used independent JavaScript binomial-tail recurrence and numerical inversion.

## 1. Confirmed narrative error

For zero failures the one-sided exact upper bound is U = 1 - alpha^(1/n). With alpha = 0.05/15 and threshold 0.01, n must exceed log(alpha)/log(0.99); the minimum integer is **568**, not approximately 830 as stated in REVIEW.md section 6. At 0/300 the bound is 1.88330086%. This does not change any verdict.

| Family size | Minimum zero-jam n | Upper bound at 0/300 (%) |
|---:|---:|---:|
| 1 | 299 | 0.9936 |
| 15 | 568 | 1.8833 |
| 30 | 637 | 2.1097 |
| 45 | 677 | 2.2420 |
| 90 | 746 | 2.4676 |

## 2. Raw-data verification

Retrieved and parsed all 13,500 JSONL records. All 13,500 pair/marking/seed keys are unique; seeds are integers in 20000–20299. There are 4,500 matched pair/seed groups, each with all three marking conditions; each of the 45 cells has 300 records. Only ok and jam outcomes occur. Independently reconstructed jam counts, discordant counts and first-turn/later counts agree with the published analysis. This verifies saved outcomes, not their mechanical generation.

## 3. Registered absolute-rate analysis

Each manufactured pair is the experimental unit. Full tooth-pairing cycle, straight flanks, loaded, delta 0.02 mm, random error 0.040, G=0.4, no eccentricity. At each marking level the registered one-sided exact Clopper–Pearson limits use alpha=0.05/15. Lower limit is BetaQuantile(alpha,k,n-k+1), upper is BetaQuantile(1-alpha,k+1,n-k), with boundary conventions. FAIL if lower >1%; pass if upper <1%; otherwise undecided.

At n=300, 0–9 jams are undecided; 10 or more fail; no count can pass. Nine failures, 36 undecided, zero passes.

| Pair | Jams at 0 / 0.5 / 1 degree | Verdicts (F=fail, U=undecided) | New/lost at 0.5 | New/lost at 1 |
|---|---|---|---|---|
| m3-e3 | 57/67/100 | F/F/F | 26/16 | 60/17 |
| m2-n1 | 64/65/69 | F/F/F | 9/8 | 17/12 |
| l2-m1 | 5/7/23 | U/U/F | 2/0 | 19/1 |
| h2-i1 | 7/7/15 | U/U/F | 4/4 | 12/4 |
| n2-o1 | 4/7/13 | U/U/F | 5/2 | 12/3 |
| e4-f1 | 1/2/6 | U/U/U | 1/0 | 5/0 |
| g2-h1 | 5/6/3 | U/U/U | 1/0 | 0/2 |
| f2-g1 | 3/2/3 | U/U/U | 0/1 | 1/1 |
| b2-c1 | 1/1/1 | U/U/U | 0/0 | 0/0 |
| b2-l1 | 1/1/1 | U/U/U | 0/0 | 0/0 |
| d2-e2 | 0/0/0 | U/U/U | 0/0 | 0/0 |
| c2-d1 | 0/0/0 | U/U/U | 0/0 | 0/0 |
| k2-e6 | 0/0/0 | U/U/U | 0/0 | 0/0 |
| e5-k1 | 0/0/0 | U/U/U | 0/0 | 0/0 |
| e1-b3 | 0/0/0 | U/U/U | 0/0 | 0/0 |

Exact limits independently calculated by binomial-tail inversion, in percent:

| k | Lower | Upper |
|---:|---:|---:|
| 0 | 0.0000 | 1.8833 |
| 1 | 0.0011 | 2.5995 |
| 2 | 0.0280 | 3.2159 |
| 3 | 0.0976 | 3.7833 |
| 4 | 0.2004 | 4.3201 |
| 5 | 0.3276 | 4.8353 |
| 6 | 0.4734 | 5.3342 |
| 7 | 0.6338 | 5.8202 |
| 8 | 0.8060 | 6.2957 |
| 9 | 0.9880 | 6.7623 |
| 10 | 1.1785 | 7.2213 |
| 13 | 1.7896 | 8.5618 |
| 15 | 2.2233 | 9.4313 |
| 23 | 4.0991 | 12.7765 |
| 57 | 13.2772 | 25.8359 |
| 64 | 15.3003 | 28.3943 |
| 65 | 15.5919 | 28.7572 |
| 67 | 16.1769 | 29.4812 |
| 69 | 16.7644 | 30.2029 |
| 100 | 26.1311 | 41.1307 |

## 4. Registered paired McNemar analysis

Same seed across marking conditions; new jams b and lost jams c are discordant pairs. Exact two-sided p = min(1,2 P[Binomial(b+c,0.5) <= min(b,c)]), with p=1 for no discordance. Adjust by min(1,15p).

| Contrast (1 degree vs zero) | b/c | Raw p | Adjusted p |
|---|---|---:|---:|
| m3-e3 | 60/17 | 8.90985e-7 | 1.33648e-5 |
| l2-m1 | 19/1 | 0.0000400543 | 0.000600815 |
| n2-o1 | 12/3 | 0.03515625 | 0.527344 |
| h2-i1 | 12/4 | 0.07681274 | 1 |
| m2-n1 | 17/12 | 0.45825832 | 1 |
| e4-f1 | 5/0 | 0.0625 | 0.9375 |

Other contrasts are nonsignificant. At 0.5 degree, m3-e3 has 26/16 discordances, raw p=0.1641494, adjusted p=1. No 0.5-degree comparison is significant. No significance is not equivalence. Observed 1-degree minus baseline differences: m3-e3 +14.33 percentage points; l2-m1 +6; m2-n1 +1.67. Absolute threshold failure and marking effect are distinct hypotheses: m2-n1 fails throughout without a significant marking effect.

## 5. Multiplicity assumptions

The registered divisor 15 is defensible per marking level or contrast. It is not a single experiment-wide 5% family-wise guarantee. Lower and upper directional limits do not jointly constitute a simultaneous 95% two-sided region. Bonferroni does not require independence between hypotheses. Binomial and matched tests do require independent experimental units under the assumed generating distribution; seed structure alone cannot establish this.

## 6. Post-hoc sensitivity analyses (not pre-registered)

Across 30 marking contrasts, adjusted p values for m3-e3 and l2-m1 become 2.67295e-5 and 0.00120163: both remain significant. Across 45 absolute-rate conditions, alpha=0.05/45, failure begins at **10** jams; across 90 directional bounds, alpha=0.05/90, failure begins at **11** jams. All nine observed failures have at least 13 jams, so all survive. These alternatives are separate sensitivity checks, not retrospective protocol changes. They do not jointly adjust every hypothesis in the entire experiment.

Audit trail correction: the initial chat review gave thresholds 11 and 12 respectively for the 45- and 90-test adjustments. Recalculation before publication corrects these to 10 and 11. The conclusions are unchanged.

## 7. Future certification design

Minimum fixed total n for upper bound below 1% at alpha=0.05/15, conditional on total observed failures: 0 -> 568; 1 -> 786; 2 -> 974; 3 -> 1147. These are exact-binomial thresholds, not power calculations. At true p=0.001, probability of zero jams in 568 trials is about 56.6%. Future certification should pre-specify alternative p, power, acceptance count and stopping rule. Selecting zero-jam cells after seeing results and extending until a pass creates selection/stopping concerns; use a fresh fixed-size confirmation or a valid sequential design.

## 8. Interpretation

Baseline first-turn/later jam counts: m3-e3 3/54, m2-n1 9/55, l2-m1 0/5. Full-cycle observation reveals substantial missed failures in the model. These nested outcomes are not independent binomial samples. The baseline first-turn to full-cycle increase is 18 percentage points for m3-e3 and 18.33 for m2-n1, versus marking effects of 14.33 and 1.67 respectively. The claim that horizon matters more than marking is descriptive for these pairs, not a universal ranking of interventions.

The experiment supports a marking effect at 1 degree for two pairs, not every pair. The original paper's intended horizon and meaning of the 1% rule remain unchecked. Model limitations (2D, rigid, loaded, straight flanks, fixed clearance and error parameters, numerical delta) constrain physical interpretation. The experiment does not establish historical mechanism reliability or refute the original paper on its own.

## 9. Reproduction of statistical calculations

Language-independent recipe: for binomial CDF at k, start t=(1-p)^n and s=t; for i=1..k update t=t*(n-i+1)/i*p/(1-p), s=s+t. For the lower limit invert CDF(n,k-1,p)=1-alpha; for upper invert CDF(n,k,p)=alpha using bisection. For threshold failure evaluate P[Binomial(300,0.01)>=k] < alpha. For certification evaluate CDF(n,k,0.01)<alpha. For McNemar use the formula above. Handle k=0 and k=n analytically. This recurrence is suitable for the numerical ranges here; use stable library routines for extreme tails or larger n.

## 10. Handoff to Claude Code

- Correct the approximately 830 statement to 568 in a separately attributed correction, preserving original history.
- Retain all 45 registered verdicts and the two significant paired findings.
- Clarify that the registered multiplicity families are per marking level/contrast; do not claim experiment-wide simultaneous coverage.
- Keep the stricter sensitivity analyses explicitly post hoc.
- Preserve undecided as distinct from pass; do not treat nonsignificant contrasts as equivalent.
- If undertaking further certification, register power, acceptance count and stopping rules first.
- Retain the distinction between simulated and historical physical reliability.

Overall: the narrative sample-size error is confirmed; the principal statistical conclusions survive independent review. No original files were changed by this audit note. No simulations were rerun and no researchers were contacted.
