# DART-ICD Simulation v2 — Results Review

## 1. Status

Simulation v2 is complete as a configurable research-simulation package. It is a substantial replacement for the v1 smoke test, but the included results remain synthetic evidence, not clinical validation.

### Executed workload

- **7/7 automated tests passed**.
- Engineering validation grid:
  - 36 paired synthetic datasets;
  - 8 methods per dataset;
  - 288 method-level runs;
  - 12-label balanced and 30-label unbalanced trees;
  - six scenarios.
- Confirmatory 12-label blocks:
  - six scenarios;
  - **200 paired repetitions per scenario**;
  - 1,200 paired datasets and 4,800 method-level runs;
  - 100 calibration cases and 250 test cases per repetition.
- Scale checks:
  - 30-label unbalanced tree: 50 paired repetitions for high ambiguity and model–expert mismatch;
  - 40-label unbalanced tree: 10 paired engineering repetitions for the same two scenarios.
- Combined result table:
  - **5,400 method-level rows**;
  - 44 summarized method–scenario–hierarchy groups.

Primary target levels were:

\[
\alpha=0.10,\qquad \delta=0.20.
\]

## 2. What was fixed relative to Simulation v1

Simulation v2 now includes:

1. Balanced and unbalanced trees with 12, 30, and 40 output labels.
2. Supported expert sets with one, two, or three labels.
3. Multiple simulated annotators with omission and addition errors.
4. Aggregated expert plausibility distributions distinct from latent targets.
5. Long-tail label frequencies and rare-label model penalties.
6. Structured model errors within block, within chapter, and across chapters.
7. Model–expert plausibility mismatch.
8. ID and OOD test distributions.
9. Temperature shift affecting probability-sensitive methods.
10. Flat, HNCS, APS-like, and RAPS-like nested prediction families.
11. Intersection-only, mass-only, and dual-risk ablations.
12. Macro, worst-label, frequency-group, and ambiguity-stratified coverage.
13. Monte Carlo standard errors.
14. Pareto-frontier output.
15. Sharded execution, checkpoint files, and shard merging.

## 3. Confirmatory findings on the 12-label balanced tree

The following estimates use 200 paired repetitions per scenario.

| Scenario | Method | Intersection coverage | Missed expert mass | Mean set size | Tree complexity | Set precision |
|---|---|---:|---:|---:|---:|---:|
| ID moderate | Flat dual | 0.990 | 0.104 | 1.91 | 1.71 | 0.669 |
| ID moderate | HNCS \(\gamma=2\) | 0.990 | 0.104 | 1.91 | 1.71 | 0.669 |
| ID moderate | APS-like dual | 0.908 | 0.114 | 4.05 | 3.08 | 0.379 |
| High ambiguity | Flat dual | 0.990 | 0.143 | 2.84 | 2.44 | 0.585 |
| High ambiguity | HNCS \(\gamma=2\) | 0.990 | 0.140 | 2.95 | 2.33 | 0.568 |
| Long tail | Flat dual | 0.993 | 0.099 | 1.99 | 1.70 | 0.676 |
| Long tail | HNCS \(\gamma=2\) | 0.993 | 0.099 | 1.99 | 1.70 | 0.676 |
| Model–expert mismatch | Flat dual | 0.997 | 0.164 | 4.04 | 3.12 | 0.407 |
| Model–expert mismatch | HNCS \(\gamma=2\) | 0.997 | 0.156 | 4.22 | 2.69 | 0.396 |

### Interpretation

- Flat and HNCS dual-risk methods met the two requested ID risks in all confirmatory 12-label scenarios.
- HNCS had no practical effect when the calibrated set was already small or did not complete useful subtrees.
- Under high ambiguity and model–expert mismatch, HNCS reduced tree complexity, but could increase leaf-level set size.
- APS/RAPS-like methods generally met the marginal ID targets, but returned substantially larger sets in several scenarios.

## 4. OOD and temperature-shift results

### Cross-chapter OOD shift

| Method | Intersection coverage | Missed expert mass |
|---|---:|---:|
| Flat dual | 0.662 | 0.565 |
| HNCS \(\gamma=2\) | 0.662 | 0.565 |
| APS-like dual | 0.419 | 0.691 |
| RAPS-like dual | 0.418 | 0.693 |

All methods failed the ID risk targets under cross-chapter OOD shift. This is expected and confirms that the simulation does not silently suggest OOD conformal guarantees.

### Temperature shift without rank change

| Method | Intersection coverage | Missed expert mass |
|---|---:|---:|
| Flat dual | 0.979 | 0.141 |
| HNCS \(\gamma=2\) | 0.979 | 0.141 |
| APS-like dual | 0.334 | 0.774 |
| RAPS-like dual | 0.335 | 0.772 |

The rank-only flat and HNCS families were stable because temperature scaling preserved label order. Probability-magnitude-sensitive APS/RAPS-like families deteriorated sharply without recalibration. This is a synthetic stress-test result, not a general claim that rank-only methods are superior.

## 5. Where HNCS helps and where it hurts

### 5.1. Model–expert mismatch: useful structural compression

#### 30-label unbalanced tree, 50 repetitions

Comparison of HNCS \(\gamma=4\) against flat dual-risk:

- Intersection coverage: 0.9954 → 0.9923, a decrease of 0.31% relative.
- Missed expert mass: 0.1769 → 0.1638, a reduction of 7.39%.
- Mean set size: 5.80 → 4.83, a reduction of 16.72%.
- Tree complexity: 5.48 → 2.47, a reduction of **55.05%**.
- Set precision: 0.278 → 0.361, an increase of **30.08%**.
- Extraneous burden: 4.21 → 3.22, a reduction of 23.66%.

#### 40-label unbalanced tree, 10 engineering repetitions

- Mean set size decreased by 15.18%.
- Tree complexity decreased by 50.17%.
- Set precision increased by 25.87%.
- Extraneous burden decreased by 19.65%.
- Intersection coverage decreased from 0.9976 to 0.9936.

This is the clearest synthetic condition supporting HNCS: model scores are diffuse or misaligned with expert plausibility, while relevant labels retain local hierarchy structure.

### 5.2. High ambiguity: structural compression can inflate the set

#### 30-label unbalanced tree, 50 repetitions

HNCS \(\gamma=4\) compared with flat dual-risk:

- Tree complexity decreased by 23.60%.
- Missed expert mass decreased by 2.08%.
- Mean set size increased by 22.97%.
- Set precision decreased by 10.32%.
- Extraneous burden increased by 36.44%.
- Intersection coverage decreased from 0.9810 to 0.9781.

#### 40-label unbalanced tree, 10 engineering repetitions

- Tree complexity decreased by 17.83%.
- Mean set size increased by 12.97%.
- Set precision decreased by 5.98%.
- Extraneous burden increased by 18.84%.

Therefore, HNCS is not uniformly beneficial. A higher hierarchy penalty can produce compact tree representations while exposing too many leaf labels. This negative result must remain in the paper.

## 6. Consequences for method design

1. **Gamma cannot be selected from test results.** It must be fixed using a separate validation objective.
2. A suitable validation utility is needed, for example:

\[
U(C)=|C|+\lambda_T R_T(C)+\lambda_E|C\setminus A^{sup}|,
\]

subject to risk constraints on validation data.
3. Tree complexity alone is not an adequate efficiency metric.
4. HNCS should be retained only if it improves a multi-objective Pareto frontier, not merely because it reduces representation complexity.
5. The paper should report scenario-specific failures rather than averaging them away.

## 7. Remaining limitations

- APS/RAPS are deterministic score-grid approximations and do not yet reproduce every detail of published implementations.
- CRSVP and the nearest existing hierarchical conformal baseline are not yet implemented in this package.
- The main 200-repetition confirmation currently uses the 12-label tree.
- Thirty-label results use 50 repetitions; 40-label results use 10 engineering repetitions.
- The annotator model remains stylized and does not include specialty-dependent competence.
- Synthetic tree complexity does not represent clinical harm.
- No result establishes clinical accuracy or utility.

## 8. Decision

Simulation v2 is suitable for:

- software verification;
- method debugging;
- preregistration of factor levels;
- selecting confirmatory simulation blocks;
- demonstrating that HNCS has both favorable and unfavorable regimes.

It is not yet the final paper experiment. Before submission:

1. Increase 30- and 40-label selected blocks to at least 200 repetitions.
2. Add the closest published hierarchical conformal baseline.
3. Lock gamma and RAPS settings on independent validation simulations.
4. Run the pre-registered risk and calibration-size blocks using sharding.
5. Report paired differences and Monte Carlo uncertainty.

## 9. Files

- `results/combined/all_runs.csv`: all executed method-level runs.
- `results/combined/all_summary.csv`: aggregated estimates and MCSEs.
- `results/combined/key_paired_comparisons.csv`: central HNCS versus flat comparisons.
- `results/combined/pareto_frontier.csv`: empirical Pareto points.
- `results/combined/test_log.txt`: automated-test log.
- `configs/paper_blocks/`: sharded paper-scale configurations.
