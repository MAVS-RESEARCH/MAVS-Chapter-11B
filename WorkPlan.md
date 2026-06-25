# MAVS Chapter 11B WorkPlan

## Source Authority

This workplan is grounded in the source documents supplied by the user and the completed Chapter 10B repository.

1. `MAVS_Chapter_11B_Implementation.pdf`
   - Controlling document for this repository.
   - Defines Chapter 11B as the complete ablation matrix for MAVS governance.
   - Requires registered ablations, controlled experiments, metric aggregation, figures and tables, reports, verification, artifact hashes, deterministic reruns, and `reproduce_all.py`.
2. `MAVS_Chapter_11B.pdf`
   - Defines Chapter 11B as the Research Bible ablation matrix.
   - Requires systematic removal of governance components and measurement of degradation in accuracy, robustness, calibration, explainability, and safety.
3. `MAVS_Research_Bible_V3.pdf`
   - Places Chapter 11 in the long-term MAVS evidence arc.
   - Defines the global standard: every layer should survive reviewer pressure through theory, evidence, explainability, governance, and reproducibility.
4. `Mavs.pdf`
   - Defines MAVS as the governance-first tuple `M = (X, Phi, F, G, A, W, P, Theta, Pi)`.
   - Requires all specialists to speak, diagnostics, severity aggregation, contextual rebalancing, organs, threshold policy, hard veto behavior, governed consensus, and deterministic explanation traces.
   - Defines the trace fields that Chapter 11B must preserve and ablate: `r`, `w`, `z`, `a`, `m`, `theta`, `R`, decision, veto state, and policy metadata.
5. `MAVS Research Bible - Chapter 10B Completion Report Final.pdf`
   - Confirms Chapter 10B is complete and verified.
   - Establishes that MAVS-GC is best understood as a robustness, vetting, safety, and failure-management architecture rather than a pure accuracy maximizer.
6. `MAVS Research Bible - Chapter 10B Completion Report.pdf`
   - Defines the Chapter 10B robustness benchmark foundation: four datasets, five systems, nine corruption families, corruption levels, robustness curves, governance traces, stress matrices, and reports.
7. `Robustness Highlights Chapter 10B.pdf` and `MAVS_Chapter10B_Corrected_Final_Numbers_Report.pdf`
   - Provide the strongest completed Chapter 10B findings that Chapter 11B must explain by ablation.
   - Specialist failure and high-corruption regimes are mandatory stress slices.
8. `MAVS Chapter 11C Practical Implementation.pdf`
   - Adjacent chapter only, not controlling for this repository.
   - Used as a structural reference for ablation registry discipline, no-tuning rules, component contribution metrics, and trace contribution scoring.

When documents conflict, `MAVS_Chapter_11B_Implementation.pdf` controls this repository. Supporting documents add stricter requirements when they do not move the work outside Chapter 11B.

## Mission

Chapter 11B answers the question:

**Which MAVS governance components contribute to prediction quality, robustness, calibration, explainability, safety, traceability, consensus stability, and governance stability?**

The repository will systematically remove MAVS governance components, run every registered ablation through controlled clean and robustness experiments, quantify degradation, rank component contributions, and verify that every claim is backed by reproducible artifacts.

## Scope Boundary

In scope:

- Import the completed Chapter 10B repository as the frozen robustness foundation.
- Import Chapter 10B's Chapter 10A-derived trained specialists, baselines, datasets, splits, corruption grids, trace schema, manifests, and verification evidence through Chapter 10B artifacts.
- Define an ablation registry before execution.
- Run full Pure MAVS-GC and every ablated MAVS-GC variant across:
  - all Chapter 10B datasets,
  - all locked and audit splits,
  - all seeds,
  - all split schedules,
  - all initialization schedules exposed by the upstream artifacts,
  - all specialist compositions exposed by the upstream artifacts,
  - all Chapter 10B corruption families and levels,
  - clean anchors,
  - locked mode,
  - audit mode.
- Keep non-MAVS-GC Chapter 10B systems as external controls:
  - Single Model,
  - Mean Ensemble,
  - Static Weighted Ensemble,
  - Veto MAVS.
- Measure accuracy, F1, precision, recall, AUROC where appropriate, calibration error, Brier score, negative log loss where probabilities are available, unsafe acceptance, rejection rate, robustness curve area, prediction stability, decision stability, consensus stability, governance stability, trace stability, confidence intervals, variance, runtime, and artifact completeness.
- Produce ablation tables, degradation rankings, contribution scores, calibration plots, robustness plots, explainability summaries, governance summaries, and a claim-support ledger.
- Verify artifact hashes, registry integrity, experiment completeness, deterministic reruns, no hidden tuning, no retraining, locked/audit separation, and full reproduction from a clean checkout.

Out of scope:

- Training new models for Chapter 11B performance improvement.
- Tuning specialists, ensemble weights, thresholds, corruption levels, ablation definitions, or metrics after results are inspected.
- Making universal superiority claims outside the Chapter 10B datasets, systems, corruption families, and modes.
- Chapter 11C reproducibility-specific claims unless they are directly needed as supporting stability metrics for Chapter 11B.
- Governance learning, self-governance, cross-domain validation, adversarial red-team expansion, or new theorem proofs.

## No-Training And Anti-Overfitting Contract

The normal Chapter 11B execution path trains no models. It imports frozen Chapter 10B artifacts and evaluates registered ablations.

If upstream artifacts are missing:

- Phase 1 must stop and record the blocker in `Path.md`.
- A reconstruction-only pass may be allowed only to reproduce the frozen Chapter 10A or Chapter 10B artifacts from upstream final configs, splits, seeds, and manifests.
- Reconstruction is not Chapter 11B model development and must be labeled as upstream artifact recovery.
- No Chapter 11B ablation result may influence reconstruction settings.

If any model reconstruction is unavoidable, the model must be brutally evaluated on benchmarks entirely separate from its training, validation, and calibration data:

- Clean locked benchmark.
- Clean audit benchmark.
- Locked corruption benchmark with frozen Chapter 10B corruption seeds.
- Audit corruption benchmark with independent Chapter 10B audit seeds.
- Specialist-failure high-stress benchmark.
- High-corruption regime benchmark using corruption levels `>= 0.6`.
- Optional shadow verification seeds that are never used for tuning or claim selection.

No final claim may use training, validation, calibration, exploratory, or tuning metrics as evidence. Final claims must cite locked and audit artifacts produced after the registry and configs are hash-locked.

## Repository Contract

This repository will be a reproducible Python benchmark package. It should follow the implementation style already used in `MAVS-Ch10B`: source code under `src/`, scripts under `scripts/`, configs under `configs/`, results under `results/`, tests under `tests/`, and a detailed implementation trail in `Path.md`.

Planned top-level structure:

```text
configs/
  ch10b_import/
  ablations/
  experiments/
  reports/
external/
  ch10b/
src/
  mavs_ch11b/
    adapters/
    ablations/
    experiments/
    metrics/
    reporting/
    verification/
    cli.py
tests/
results/
  ch10b_import/
  ablation_registry/
  experiment_runs/
  metrics/
  figures/
  reports/
  verification/
scripts/
docs/
WorkPlan.md
Path.md
```

Generated heavy traces, predictions, temporary extracted data, and intermediate caches should be ignored unless a later release decision explicitly tracks them. Small final reports, tables, figures, manifests, artifact inventories, and verification reports should be tracked.

## Required Ablation Registry

Every ablation must be registered before execution with:

- `ablation_id`
- `ablation_name`
- `component_removed`
- `mavs_component`
- `hypothesis`
- `expected_accuracy_effect`
- `expected_robustness_effect`
- `expected_calibration_effect`
- `expected_explainability_effect`
- `expected_safety_effect`
- `expected_trace_effect`
- `expected_rejection_tradeoff`
- `allowed_fields_changed`
- `forbidden_fields_changed`
- `upstream_inputs_required`
- `config_hash`
- `registry_hash`
- `locked_manifest_path`
- `exploratory_allowed`

Minimum registry entries:

| ID | Ablation | Component Removed Or Altered | Primary Purpose |
| --- | --- | --- | --- |
| `FULL-000` | Full Pure MAVS-GC | None | Reference system for all degradation and contribution scores. |
| `ABL-001` | No Diagnostics | Set diagnostic vector `z = 0` before aggregation. | Measure diagnostic contribution to robustness and safety. |
| `ABL-002` | No Severity | Compute `z` but set severity `a = 0`. | Isolate severity pressure from raw diagnostics. |
| `ABL-003` | Static Severity | Replace per-example severity with a predeclared constant. | Test whether adaptive severity matters beyond a fixed caution level. |
| `ABL-004` | Random Severity | Replace severity with matched-distribution random severity. | Test whether semantic row alignment matters. |
| `ABL-005` | No Rebalancer | Replace contextual weights `W` with uniform or fixed weights. | Measure adaptive reweighting contribution. |
| `ABL-006` | Static Rebalancer | Use static weighted ensemble weights. | Separate static weighting from contextual governance. |
| `ABL-007` | No Organs | Set mitigation evidence `m = 0`. | Measure organ and mitigation contribution. |
| `ABL-008` | No Severity Term | Set threshold severity coefficient `lambda = 0`. | Test whether flags raise the acceptance threshold under stress. |
| `ABL-009` | No Mitigation Term | Set mitigation coefficient `delta = 0`. | Test whether organs control over-rejection. |
| `ABL-010` | Static Threshold | Set `theta = theta_0`. | Remove adaptive thresholding. |
| `ABL-011` | No Hard Veto | Disable hard veto behavior. | Measure extreme-risk protection. |
| `ABL-012` | Soft Veto | Replace hard veto with a threshold penalty. | Measure safety versus smoothness tradeoff. |
| `ABL-013` | Shuffled Threshold | Shuffle `theta` across examples within a run. | Test row-aligned policy semantics. |
| `ABL-014` | No Trace Persistence | Preserve decisions but suppress or blank trace fields. | Measure explainability and traceability contribution. |
| `ABL-015` | Consensus-Only MAVS | Remove diagnostics, severity, organs, adaptive threshold, and hard veto. | Test whether the governance stack explains MAVS-GC's advantage beyond ensemble consensus. |

These ablations cover the governance parts of the MAVS tuple: `G`, `A`, `W`, `P`, `Theta`, veto behavior inside `Pi`, and trace persistence. `X`, `Phi`, and `F` are not governance components and must not be changed by Chapter 11B ablations.

## Phase 1 - Foundation Import And Ablation Registry

### Scope

Build the repository foundation, import the completed Chapter 10B benchmark state, and lock the complete ablation registry before any ablation experiment is run.

This phase implements the Chapter 11B requirements:

- Build registry.
- Register every ablation before execution.
- Lock identifiers, removed components, hypotheses, expected effects, configuration hashes, permitted changes, and manifests.
- Preserve the Chapter 10B foundation without retraining or tuning.

### Files And Directories To Create

```text
pyproject.toml
README.md
.gitignore
configs/ch10b_import/source.yaml
configs/ablations/ablation_registry.yaml
configs/ablations/ablation_defaults.yaml
configs/experiments/experiment_matrix.yaml
external/ch10b/.gitkeep
src/mavs_ch11b/__init__.py
src/mavs_ch11b/cli.py
src/mavs_ch11b/adapters/__init__.py
src/mavs_ch11b/adapters/ch10b_source.py
src/mavs_ch11b/adapters/ch10b_artifacts.py
src/mavs_ch11b/adapters/ch10b_systems.py
src/mavs_ch11b/ablations/__init__.py
src/mavs_ch11b/ablations/registry.py
src/mavs_ch11b/ablations/spec.py
src/mavs_ch11b/ablations/transforms.py
src/mavs_ch11b/verification/hash_utils.py
src/mavs_ch11b/verification/import_audit.py
scripts/import_ch10b_foundation.py
scripts/build_ablation_registry.py
results/ch10b_import/.gitkeep
results/ablation_registry/.gitkeep
tests/test_ch10b_import_contract.py
tests/test_ablation_registry_complete.py
tests/test_ablation_registry_hash_locked.py
tests/test_ablation_allowed_fields.py
tests/test_no_retraining_guard.py
tests/test_no_result_dependent_registry_changes.py
```

### Code To Produce And How It Will Be Coded

- Implement a Chapter 10B source locator that supports:
  - default local path `C:\Users\Saif malik\MAVS-Ch10B`,
  - environment override `MAVS_CH10B_ROOT`,
  - config override in `configs/ch10b_import/source.yaml`.
- Implement an import validator that checks:
  - Chapter 10B git commit,
  - `WorkPlan.md`,
  - `Path.md`,
  - `results/reports/artifact_inventory.json`,
  - `results/reports/verification_report.md`,
  - stress run manifests,
  - metric manifests,
  - robustness reports,
  - corruption grid manifests,
  - trace indexes and required trace fields.
- Implement canonical hashing with stable JSON serialization and SHA-256.
- Implement `AblationSpec` as a typed dataclass or lightweight schema with explicit allowed and forbidden fields.
- Implement registry loading and validation with `PyYAML`, `dataclasses`, and strict error messages.
- Implement transform functions that operate only on governance state fields:
  - diagnostics `z`,
  - severity `a`,
  - weights `w`,
  - mitigation `m`,
  - threshold `theta`,
  - hard veto flag,
  - trace persistence fields.
- Explicitly block transforms from changing:
  - input features,
  - labels,
  - train/test splits,
  - specialist scores,
  - specialist checkpoints,
  - corruption definitions,
  - metric definitions,
  - random seeds after lock.

### Model Training And Benchmarking Rule

No models are trained in Phase 1. If Chapter 10B artifacts are missing, Phase 1 fails fast and records the blocker in `Path.md`. No ablation execution may start until import hashes and the registry hash are locked.

### Acceptance Criteria

- Chapter 10B source is found or a hard blocker is recorded.
- Chapter 10B verification report is found and marked pass.
- Chapter 10B artifact inventory is hash-verified.
- All minimum ablations are present.
- Every ablation has allowed and forbidden field declarations.
- Registry manifest and hash are written.
- No local training artifacts are created.
- Tests for import, registry completeness, and no-retraining pass.
- `Path.md` records the source documents reviewed, Chapter 10B import status, registry hash, files created, tests run, and any deviations from this plan.

## Phase 2 - Controlled Clean And Robustness Ablation Experiments

### Scope

Execute clean and corruption experiments for the full MAVS-GC system, every registered ablation, and the Chapter 10B baseline controls under identical upstream data, seeds, splits, initializations, specialist compositions, corruption grids, locked mode, and audit mode.

This phase implements the Chapter 11B requirements:

- Execute clean experiments.
- Run every baseline and every ablation across all required dimensions.
- Separate locked mode and audit mode.
- Permit no post-hoc tuning.

### Files And Directories To Create

```text
configs/experiments/locked_clean_ablation_matrix.yaml
configs/experiments/audit_clean_ablation_matrix.yaml
configs/experiments/locked_corruption_ablation_matrix.yaml
configs/experiments/audit_corruption_ablation_matrix.yaml
src/mavs_ch11b/experiments/__init__.py
src/mavs_ch11b/experiments/governance_state.py
src/mavs_ch11b/experiments/runner.py
src/mavs_ch11b/experiments/matrix.py
src/mavs_ch11b/experiments/trace_writer.py
src/mavs_ch11b/experiments/run_manifest.py
src/mavs_ch11b/adapters/ch10b_runner.py
scripts/run_locked_clean_ablation_matrix.py
scripts/run_audit_clean_ablation_matrix.py
scripts/run_locked_corruption_ablation_matrix.py
scripts/run_audit_corruption_ablation_matrix.py
results/experiment_runs/locked_clean/.gitkeep
results/experiment_runs/audit_clean/.gitkeep
results/experiment_runs/locked_corruption/.gitkeep
results/experiment_runs/audit_corruption/.gitkeep
tests/test_clean_ablation_matrix_complete.py
tests/test_corruption_ablation_matrix_complete.py
tests/test_locked_audit_separation.py
tests/test_identical_inputs_across_ablation_variants.py
tests/test_identical_corruptions_across_ablation_variants.py
tests/test_no_tuning_guard.py
tests/test_all_specialists_still_speak.py
tests/test_ablation_transform_boundaries.py
```

### Code To Produce And How It Will Be Coded

- Implement a `GovernanceState` record containing specialist support `r`, weights `w`, diagnostics `z`, severity `a`, mitigation `m`, threshold `theta`, consensus `R`, decision, rejection state, hard veto state, and trace metadata.
- Adapt Chapter 10B runners so that every specialist still evaluates every input before any ablation transform is applied.
- Apply ablations at the governance boundary:
  - copy immutable upstream specialist outputs,
  - transform only the fields allowed by the registry,
  - recompute consensus, threshold, veto, rejection, decision, and trace fields as required,
  - write the transformed state with a schema hash.
- Use immutable run manifests that record:
  - Chapter 10B import hash,
  - registry hash,
  - experiment config hash,
  - dataset id,
  - split id,
  - seed,
  - initialization schedule,
  - specialist composition,
  - system id,
  - ablation id,
  - corruption family,
  - corruption level,
  - locked or audit mode,
  - output hashes.
- Write rows and indexes:
  - `locked_clean_ablation_rows.csv`
  - `audit_clean_ablation_rows.csv`
  - `locked_corruption_ablation_rows.csv`
  - `audit_corruption_ablation_rows.csv`
  - `*_trace_index.csv`
  - `*_run_manifests.jsonl`
  - `*_manifest.json`
- Preserve Chapter 10B clean anchors and corruption levels, including `0.0`, `0.05`, `0.1`, `0.2`, `0.4`, `0.6`, `0.8`, and `1.0` when available from the upstream grid.
- Treat specialist failure and high-corruption `>= 0.6` as mandatory slices, not optional analysis.

### Model Training And Benchmarking Rule

No models are trained in Phase 2. All final benchmarking is done on frozen locked and audit splits inherited from Chapter 10B. Locked results are used for primary estimates; audit results are used as independent confirmation. Any exploratory smoke run must be labeled `exploratory` and cannot support final claims.

### Acceptance Criteria

- Full Pure MAVS-GC and every registered ablation are executed.
- Chapter 10B baseline controls are included as external references.
- Clean and corruption matrices are complete.
- Locked and audit outputs are separate.
- Every ablation uses identical upstream inputs and corruptions as its paired full-system run.
- No training protocol, split, seed, corruption, metric, or threshold tuning changes occur after registry lock.
- All run manifests and trace indexes are hashed.
- Tests for matrix completeness, input identity, corruption identity, no-tuning, all-specialists-speak, and transform boundaries pass.
- `Path.md` records every command, output path, manifest hash, row count, test result, and any deviation.

## Phase 3 - Metric Aggregation And Component Contribution Scores

### Scope

Aggregate the raw experiment rows into Chapter 11B metrics and compute per-component degradation and contribution scores.

This phase implements the Chapter 11B requirements:

- Aggregate metrics.
- Collect accuracy, F1, precision, recall, AUROC where appropriate, calibration error, prediction stability, decision stability, consensus stability, governance stability, trace stability, confidence intervals, rejection rate, variance, and execution statistics.

### Files And Directories To Create

```text
src/mavs_ch11b/metrics/__init__.py
src/mavs_ch11b/metrics/classification.py
src/mavs_ch11b/metrics/calibration.py
src/mavs_ch11b/metrics/robustness.py
src/mavs_ch11b/metrics/stability.py
src/mavs_ch11b/metrics/governance.py
src/mavs_ch11b/metrics/contribution.py
src/mavs_ch11b/metrics/statistics.py
scripts/build_ablation_metrics.py
scripts/build_component_contribution_scores.py
scripts/build_specialist_failure_slices.py
scripts/build_high_corruption_slices.py
results/metrics/locked_clean/.gitkeep
results/metrics/audit_clean/.gitkeep
results/metrics/locked_corruption/.gitkeep
results/metrics/audit_corruption/.gitkeep
results/metrics/contribution/.gitkeep
tests/test_metric_definitions.py
tests/test_calibration_metric_definitions.py
tests/test_contribution_score_definitions.py
tests/test_confidence_interval_definitions.py
tests/test_trace_stability_definitions.py
tests/test_specialist_failure_slice_required.py
tests/test_high_corruption_slice_required.py
```

### Code To Produce And How It Will Be Coded

- Implement classification metrics:
  - accuracy,
  - F1,
  - precision,
  - recall,
  - AUROC when probability scores and both classes are present.
- Implement calibration metrics:
  - expected calibration error,
  - maximum calibration error,
  - Brier score,
  - negative log loss when probability clipping is valid and documented.
- Implement robustness metrics:
  - unsafe acceptance rate,
  - rejection rate,
  - failure rate,
  - robustness curve area,
  - degradation by corruption family and level.
- Implement stability metrics:
  - prediction stability,
  - decision stability,
  - consensus stability,
  - governance stability,
  - trace stability,
  - run-to-run agreement,
  - variance across seeds and schedules.
- Implement statistics:
  - paired bootstrap confidence intervals,
  - seed-level variance,
  - audit confirmation deltas,
  - execution time and row-count summaries.
- Implement component contribution scores:
  - `accuracy_contribution = accuracy_full - accuracy_ablated`
  - `f1_contribution = f1_full - f1_ablated`
  - `calibration_contribution = calibration_error_ablated - calibration_error_full`
  - `unsafe_acceptance_contribution = unsafe_acceptance_ablated - unsafe_acceptance_full`
  - `rejection_burden = rejection_rate_ablated - rejection_rate_full`
  - `prediction_stability_contribution = prediction_stability_full - prediction_stability_ablated`
  - `decision_stability_contribution = decision_stability_full - decision_stability_ablated`
  - `consensus_stability_contribution = consensus_stability_full - consensus_stability_ablated`
  - `governance_stability_contribution = governance_stability_full - governance_stability_ablated`
  - `trace_stability_contribution = trace_stability_full - trace_stability_ablated`
  - `robustness_contribution = robustness_area_full - robustness_area_ablated`
  - `stability_per_rejection = stability_gain / max(rejection_increase, epsilon)`
  - `corruption_amplification = contribution_under_corruption - contribution_under_clean`
- Keep locked and audit metrics separate, then create paired comparison tables that show whether audit confirms, weakens, or contradicts locked findings.

### Model Training And Benchmarking Rule

No models are trained in Phase 3. Metric code cannot inspect training, validation, or calibration rows except through upstream final artifact metadata. Metrics must be computed only from final clean and corruption experiment outputs.

### Acceptance Criteria

- Metric rows cover every required dataset, split, system, ablation, corruption family, corruption level, seed, specialist composition, locked mode, and audit mode.
- Clean and corruption results are separated.
- Specialist-failure tables are generated.
- High-corruption `>= 0.6` tables are generated.
- Confidence intervals are generated for all final aggregate claims where sample size permits.
- Every contribution score compares an ablated system against the full Pure MAVS-GC reference using identical rows.
- No metric definition changes after result inspection.
- Tests for metric definitions, calibration definitions, contribution scores, confidence intervals, trace stability, specialist failure, and high-corruption slices pass.
- `Path.md` records metrics produced, row counts, hashes, test outputs, and deviations.

## Phase 4 - Figures, Tables, And Reviewer-Facing Evidence

### Scope

Build all reviewer-facing tables and figures required to interpret the ablation matrix.

This phase implements the Chapter 11B requirements:

- Build figures and tables.
- Produce ablation tables, degradation rankings, contribution scores, calibration plots, robustness plots, explainability summaries, and governance summaries.

### Files And Directories To Create

```text
src/mavs_ch11b/reporting/__init__.py
src/mavs_ch11b/reporting/tables.py
src/mavs_ch11b/reporting/figures.py
src/mavs_ch11b/reporting/rankings.py
src/mavs_ch11b/reporting/calibration_plots.py
src/mavs_ch11b/reporting/robustness_plots.py
src/mavs_ch11b/reporting/governance_summaries.py
scripts/build_ablation_tables.py
scripts/build_ablation_figures.py
scripts/build_degradation_rankings.py
results/reports/ablation_summary_table.csv
results/reports/degradation_rankings.csv
results/reports/component_contribution_scores.csv
results/reports/calibration_summary.csv
results/reports/robustness_summary.csv
results/reports/governance_summary.csv
results/reports/explainability_summary.csv
results/figures/.gitkeep
tests/test_required_tables_exist.py
tests/test_required_figures_exist.py
tests/test_figure_inputs_match_metric_hashes.py
tests/test_degradation_rankings_reproducible.py
```

### Code To Produce And How It Will Be Coded

- Build tables with deterministic sorting and explicit metric definitions in metadata sidecars.
- Build required tables:
  - full versus ablated summary,
  - ablation degradation ranking,
  - component contribution scores,
  - locked versus audit confirmation table,
  - clean versus corruption contribution table,
  - specialist-failure ablation table,
  - high-corruption ablation table,
  - safety and rejection tradeoff table,
  - calibration degradation table,
  - trace stability and trace availability table,
  - execution statistics table.
- Build required figures:
  - accuracy degradation by ablation,
  - F1 degradation by ablation,
  - unsafe acceptance by ablation,
  - rejection tradeoff by ablation,
  - calibration error by ablation,
  - robustness curves by ablation,
  - specialist-failure robustness by ablation,
  - high-corruption robustness by ablation,
  - prediction stability by ablation,
  - decision stability by ablation,
  - consensus stability by ablation,
  - governance stability by ablation,
  - trace stability by ablation,
  - contribution heatmap.
- Use `pandas` for tables and `matplotlib` for figures unless the codebase later standardizes another plotting dependency.
- Store every figure's input metric hash in a sidecar manifest.
- Keep negative, mixed, or null findings visible. A component that does not help must still appear in tables and reports.

### Model Training And Benchmarking Rule

No models are trained in Phase 4. Figures and tables are derived only from Phase 3 metric artifacts. No figure-building script may recalculate metrics differently from Phase 3.

### Acceptance Criteria

- All required tables exist.
- All required figures exist.
- Every figure references the metric file hash used to build it.
- Rankings are deterministic and reproducible.
- Locked and audit evidence are visibly separated or explicitly paired.
- Specialist-failure and high-corruption slices are present.
- Negative and mixed results are included, not filtered out.
- Tests for tables, figures, metric-hash linkage, and ranking reproducibility pass.
- `Path.md` records generated tables, figures, hashes, and verification results.

## Phase 5 - Reports And Claim-Support Ledger

### Scope

Generate the Chapter 11B reports and a claim-support ledger linking every scientific statement to generated artifacts.

This phase implements the Chapter 11B requirements:

- Generate reports.
- Produce ablation reports, explainability summaries, governance summaries, and claim-support ledger.
- Link every claim to artifacts.

### Files And Directories To Create

```text
configs/reports/ch11b_ablation_report.yaml
src/mavs_ch11b/reporting/claim_ledger.py
src/mavs_ch11b/reporting/report_builder.py
src/mavs_ch11b/reporting/markdown.py
scripts/build_ablation_report.py
scripts/build_claim_support_ledger.py
results/reports/chapter_11b_ablation_report.md
results/reports/calibration_ablation_report.md
results/reports/robustness_ablation_report.md
results/reports/safety_ablation_report.md
results/reports/explainability_ablation_report.md
results/reports/governance_ablation_report.md
results/reports/claim_support_ledger.csv
results/reports/claim_support_ledger.json
tests/test_report_claims_reference_artifacts.py
tests/test_report_inputs_complete.py
tests/test_claim_ledger_complete.py
tests/test_report_negative_results_present.py
tests/test_no_universal_claims.py
```

### Code To Produce And How It Will Be Coded

- Implement a report builder that reads only Phase 3 and Phase 4 artifacts.
- Implement a claim ledger with:
  - `claim_id`,
  - claim text,
  - claim type,
  - metric artifact paths,
  - table paths,
  - figure paths,
  - source config hashes,
  - locked evidence status,
  - audit evidence status,
  - limitations.
- Generate reports that answer:
  - Which governance components improve prediction quality?
  - Which governance components improve robustness?
  - Which governance components improve calibration?
  - Which governance components improve safety?
  - Which governance components preserve explainability and traceability?
  - Which governance components stabilize consensus and governance behavior?
  - Which effects are clean-only, corruption-only, specialist-failure-specific, or high-corruption-specific?
  - Which improvements are paid for through higher rejection?
- Explicitly state when:
  - ablation effects are negative,
  - ablation effects are mixed,
  - audit evidence weakens locked evidence,
  - rejection explains apparent safety gains,
  - trace removal affects explainability but not predictive metrics,
  - Chapter 11B cannot support claims outside Chapter 10B scope.

### Model Training And Benchmarking Rule

No models are trained in Phase 5. Reports cannot introduce new metrics or new ablations. Any post-report exploratory observation must be labeled exploratory and excluded from final claims unless the registry is intentionally versioned and the experiment rerun from scratch.

### Acceptance Criteria

- Chapter 11B ablation report exists.
- Calibration, robustness, safety, explainability, and governance reports exist.
- Claim-support ledger exists in CSV and JSON.
- Every claim references existing artifacts.
- Every referenced artifact hash matches the current inventory.
- Reports distinguish locked from audit evidence.
- Reports distinguish clean from corruption evidence.
- Reports distinguish stability from variance.
- Reports state rejection tradeoffs plainly.
- Reports state negative and mixed ablations plainly.
- Tests for claim references, input completeness, ledger completeness, negative results, and no universal claims pass.
- `Path.md` records reports produced, claim ledger counts, hashes, tests, and deviations.

## Phase 6 - Verification, Reproduction, And Release Readiness

### Scope

Verify the complete Chapter 11B artifact so the repository can be rerun from a clean checkout and every claim can be audited.

This phase implements the Chapter 11B requirements:

- Verify artifacts and reproducibility.
- Hash every artifact.
- Validate experiment completeness.
- Verify registry integrity.
- Ensure deterministic reruns.
- Confirm no hidden tuning.
- Provide `reproduce_all.py`.

### Files And Directories To Create

```text
src/mavs_ch11b/verification/__init__.py
src/mavs_ch11b/verification/artifact_inventory.py
src/mavs_ch11b/verification/release_gate.py
src/mavs_ch11b/verification/reproducibility.py
src/mavs_ch11b/verification/registry_audit.py
src/mavs_ch11b/verification/no_tuning.py
scripts/hash_artifacts.py
scripts/verify_artifacts.py
scripts/reproduce_all.py
results/verification/artifact_inventory.json
results/verification/verification_report.md
results/verification/release_manifest.json
tests/test_artifact_inventory_complete.py
tests/test_hash_verification.py
tests/test_registry_integrity_verification.py
tests/test_experiment_completeness_verification.py
tests/test_deterministic_rerun_smoke.py
tests/test_no_hidden_tuning_verification.py
tests/test_locked_audit_release_separation.py
tests/test_reproduce_all.py
tests/test_path_records_all_phase_evidence.py
```

### Code To Produce And How It Will Be Coded

- Implement `hash_artifacts.py` to inventory:
  - configs,
  - registry files,
  - scripts,
  - source files,
  - tests,
  - run manifests,
  - metric tables,
  - figures,
  - reports,
  - claim ledgers,
  - verification outputs.
- Implement `verify_artifacts.py` with gates for:
  - required files exist,
  - hashes match,
  - Chapter 10B import is unchanged,
  - registry hash is unchanged after execution,
  - every ablation is executed,
  - every baseline control is executed,
  - clean matrix is complete,
  - corruption matrix is complete,
  - locked and audit outputs are separate,
  - specialist-failure slice exists,
  - high-corruption slice exists,
  - metric coverage is complete,
  - report claims reference artifacts,
  - no retraining occurred,
  - no hidden tuning occurred,
  - deterministic smoke rerun matches expected hashes,
  - `Path.md` records all phase evidence.
- Implement `reproduce_all.py` with run modes:
  - `--run-mode smoke` for fast validation,
  - `--run-mode final` for release validation,
  - `--execution-mode prepared` to verify existing artifacts,
  - `--execution-mode full` to rerun the complete matrix when upstream artifacts are available.
- Record final command lines and outputs in `Path.md`.

### Model Training And Benchmarking Rule

No models are trained in Phase 6. Verification must fail if Chapter 11B creates model checkpoints, changes upstream training configs, or records forbidden training commands. If reconstruction-only upstream artifacts were used, verification must prove final Chapter 11B evidence came from independent locked and audit benchmarks, not training or calibration data.

### Acceptance Criteria

- `scripts/reproduce_all.py --run-mode final` passes in prepared-checkout mode.
- `scripts/verify_artifacts.py` passes.
- `scripts/hash_artifacts.py` writes a complete inventory.
- Full test suite passes.
- Registry integrity is verified.
- Experiment completeness is verified.
- Deterministic smoke rerun is verified.
- No hidden tuning is detected.
- No retraining is detected.
- Every claim references generated artifacts.
- `Path.md` is complete and mirrors the WorkPlan phase structure with evidence for every phase.
- Final release manifest is written.

## Path.md Update Protocol

`Path.md` is the implementation ledger for this repository. It must be updated as work proceeds, not reconstructed only at the end.

For every phase, `Path.md` must record:

- WorkPlan phase and section followed.
- Files and directories created.
- Code produced and how it maps to this plan.
- Commands run.
- Test outputs.
- Benchmark outputs.
- Model training status, including explicit confirmation that no Chapter 11B model training occurred.
- Artifact paths.
- Artifact hashes.
- Row counts and matrix completeness counts.
- Deviations from `WorkPlan.md`.
- Whether deviations were justified, unresolved, or require follow-up.
- Whether claims are supported by locked evidence, audit evidence, both, or neither.

No phase is complete until `Path.md` states whether the implementation follows this WorkPlan and provides evidence.
