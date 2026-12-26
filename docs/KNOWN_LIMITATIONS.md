# Known limitations

Updated 2026-09-01, after the WP1/WP3 release. Items resolved by that release
are kept in a separate section rather than deleted, so the record of what was
once true remains auditable.

## Open

1. Expert targets are simulated through a stylized majority aggregation
   protocol, not a full Dawid-Skene or annotator-specialty model.
2. Synthetic hierarchies mimic chapters, blocks, and labels but are not the
   Vietnamese ICD catalogue.
3. The HNCS closure objective values taxonomy compactness, not clinical harm.
   The same applies to CRSVP's representation complexity.
4. Full-paper configuration is computationally large and should be executed in
   pre-registered blocks.
5. OOD scenarios do not carry a conformal guarantee without recalibration or a
   shift-aware method.
6. **No expert data exists.** Every result in this repository is simulation
   evidence. Nothing here supports a claim about real clinical disagreement.
7. **The systematic novelty review (WP2) has not been done.** No novelty or
   "first" claim is permitted on the basis of this repository.
8. CRSVP is reproduced as a *set family* inside DART's dual-risk calibration,
   not as the paper's single-risk calibrator. The comparison is therefore
   "which family behaves better at equal dual-risk targets", not "does DART
   reproduce the paper's reported numbers". The latter was never the goal, but
   the distinction matters when citing the baseline.
9. The randomization term is available for the score-grid families (APS, RAPS)
   only. The rank-based families (flat, HNCS, CRSVP) index directly on set
   inclusion and have no continuous score to randomize, so all families are
   compared in deterministic form in the primary tables.
10. The validation utility weights (lambda_T = lambda_E = 1.0) are an assumption.
    The source report gives the functional form but not the coefficients.
11. **Synthetic case generation is sensitive to the Python hash seed (DEV-012).** The
    annotator generator consumes RNG draws while walking an unsorted `frozenset`, so the
    same NumPy seed can yield different cases under different hash seeds. The hash seed of
    the of-record runs is unknown; the supplementary grid
    `results/wp3b_confirmatory_20260911` pins `PYTHONHASHSEED=0`. Decided 2026-09-16: keep
    the of-record results and leave the generator unchanged. The two passes were compared
    directly and no decision flips - G2 is 2/12 on both, on the same two `q_mismatch` cells,
    and the five changed decision-table values only move between `negligible` and
    `indistinguishable`. Any run-level number quoted across the two passes must say which
    pass it came from. Evidence:
    `BaoCao/TriTam/du_lieu/20260912_WP3B_HASHSEED_PROBE_v1.0.json` and
    `BaoCao/MinhHien/file_nop/20260915_WP8_H4_WP3B_CONFIRMATORY_REVIEW_v0.1.md`.
12. **No research ethics committee has reviewed or approved this study (DEV-057, 2026-11-18).**
    On the advisor's direction, the inquiry letters to ethics committees were not sent. The
    pilot rests instead on the agreement of Saigon Healthcare General Clinic (doctors may
    annotate; the clinic is the collaborating site; its agreement stands in for committee
    review) plus the advisor's email. As of 2026-11-18 the clinic's agreement is verbal and
    neither document is in the repository, so the WP6 gate is closed. No report, slide or paper
    may say the study was reviewed, approved or exempted by an ethics committee (HĐĐĐ). State
    what exists: the clinic's written agreement (once it exists) and the advisor's direction.
    The clinic's document is itself not an ethics committee decision. Request letter and form:
    `BaoCao/BaThanh/file_nop/thu_ben_ngoai/20261118_WP6_THU_XIN_VAN_BAN_SAIGON_HEALTHCARE_v1.0.md`.
13. **The confirmatory run covers one narrow block, not the planned grid (added 2026-12-26).** It
    runs unbalanced trees with 30 and 40 labels, six scenarios, alpha = 0.10, delta = 0.20 and one
    calibration size (150), at 200 repetitions. The wider grid of the 2026-07-31 guidance (12, 30 and
    40 labels, nine scenarios, several alpha, delta and calibration sizes) has not been run as a
    confirmatory study. The pilot codebook has 15 codes, a size no confirmatory cell covers. A later
    run must not be presented as pre-registered.

## Resolved in the 2026-09-01 release

- ~~APS/RAPS implementations are deterministic score-grid approximations and
  omit randomized tie handling.~~ Randomized variants are now implemented and
  reported alongside the deterministic ones. The deterministic variants are
  retained rather than replaced, since the comparison between them is itself a
  reported result.
- ~~No nearest hierarchical conformal baseline is integrated.~~ CRSVP and
  CRSVP-3 are implemented from arXiv:2501.19038v3 and verified against
  exhaustive enumeration.
- ~~Gamma selection has no leak-free procedure.~~ Gamma is now selected on a
  disjoint validation seed stream and locked to
  `governance/LOCKED_PARAMETERS.json` before any confirmatory run reads it.
- ~~The 30-label block has 50 repetitions and the 40-label block has 10.~~ Both
  now run at 200 repetitions with reported MCSE.
