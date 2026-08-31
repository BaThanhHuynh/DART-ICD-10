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
