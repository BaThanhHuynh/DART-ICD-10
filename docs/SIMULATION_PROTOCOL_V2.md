# Simulation Protocol v2

## Primary questions

1. Do intersection and expert-mass risks meet their targets under ID exchangeability?
2. Does HNCS reduce tree representation complexity at comparable risks without excessive leaf-set inflation?
3. When does expert-mass calibration dominate intersection calibration?
4. How do long-tail, annotation noise, model–expert mismatch, and OOD shift affect marginal and subgroup coverage?
5. Do APS/RAPS react to temperature miscalibration differently from rank-only flat/HNCS families?

## Primary estimands

- Intersection coverage.
- Expected missed expert mass.
- Average set size.
- Average tree representation complexity.
- Whole-label rate.
- Set precision and extraneous burden.

## Secondary estimands

- Macro intersection coverage.
- Worst-label coverage.
- Coverage for common, medium, and rare labels.
- Coverage by ambiguity type.

## Required paired comparisons

All methods in a replicate use the same calibration and test cases. Comparisons therefore use paired replicate differences.

- HNCS gamma grid versus flat dual-risk.
- APS and RAPS versus flat dual-risk.
- Intersection-only versus mass-only versus dual-risk.
- ID calibration/test versus OOD shifted test.

## Risk interpretation

- Claims of finite-sample risk control are restricted to ID test data exchangeable with calibration.
- OOD results are empirical diagnostics only.
- Macro and worst-group metrics are descriptive unless a dedicated group-conditional method is implemented.

## Repetitions

- Validation package: 10 repetitions for engineering review.
- Main selected factorial blocks: at least 200 repetitions.
- Finite-sample coverage confirmation: preferably 500–1,000 repetitions.
- Report Monte Carlo standard errors, not percentile ranges alone.

## Method selection

- Select gamma, RAPS lambda, and model hyperparameters on a validation simulation block or a separate validation set.
- Lock the selected values before confirmatory simulation.
- Report the complete gamma efficiency curve and Pareto frontier.
