# MAVS Chapter 11B Path

## Current Status

Status: Phase 1 implemented and stress tested.

Date: 2026-06-25.

This repository currently contains the Chapter 11B execution contract in `WorkPlan.md`, this implementation ledger in `Path.md`, and the Phase 1 foundation import and ablation registry infrastructure. No Chapter 11B ablation experiments, model training, or benchmark result generation have been executed.

## Source Review

The following source documents were read through PDF text extraction before this ledger was created:

| Source | Role In WorkPlan | Status |
| --- | --- | --- |
| `C:\Users\Saif malik\Downloads\MAVS_Chapter_11B_Implementation.pdf` | Controlling Chapter 11B implementation document. | Read. |
| `C:\Users\Saif malik\Downloads\MAVS_Chapter_11B.pdf` | Short Chapter 11B ablation matrix summary. | Read. |
| `C:\Users\Saif malik\Downloads\MAVS Chapter 11C Practical Implementation.pdf` | Adjacent ablation implementation pattern; not controlling. | Read. |
| `C:\Users\Saif malik\Downloads\Robustness Highlights Chapter 10B.pdf` | Chapter 10B robustness highlights to explain by ablation. | Read. |
| `C:\Users\Saif malik\Downloads\MAVS Research Bible - Chapter 10B Completion Report Final.pdf` | Verified Chapter 10B outcome and limitations. | Read. |
| `C:\Users\Saif malik\Downloads\MAVS Research Bible - Chapter 10B Completion Report.pdf` | Chapter 10B implementation and benchmark context. | Read. |
| `C:\Users\Saif malik\Downloads\MAVS_Chapter10B_Corrected_Final_Numbers_Report.pdf` | Corrected final Chapter 10B numbers. | Read. |
| `C:\Users\Saif malik\Downloads\Mavs.pdf` | Formal MAVS definition and governance tuple. | Read. |
| `C:\Users\Saif malik\Downloads\MAVS_Research_Bible_V3.pdf` | Research Bible context and Chapter 11 mission. | Read. |

Temporary extraction outputs were created under `tmp/pdfs/extracted/` for planning. They were intermediate artifacts only, were removed after `WorkPlan.md` and `Path.md` were created, and are not part of the Chapter 11B repository deliverable.

## Repository State Observed

Local workspace:

```text
C:\Users\Saif malik\MAVS-Ch11B
```

Observed state at planning time:

- The local workspace had no tracked project files.
- `git status` reported that the workspace was not a git repository.
- The GitHub repository `https://github.com/MAVS-RESEARCH/MAVS-Chapter-11B` was checked and shown as public but empty.
- The completed Chapter 10B checkout exists locally at:

```text
C:\Users\Saif malik\MAVS-Ch10B
```

Chapter 10B observed state:

- Git branch: `main...origin/main`.
- Remote: `https://github.com/MAVS-RESEARCH/MAVS-Ch10B.git`.
- Chapter 10B contains `WorkPlan.md`, `Path.md`, source, scripts, tests, configs, reports, metrics, figures, stress run manifests, and verification outputs.
- Chapter 10B verification report status: `pass`.
- Chapter 10B artifact inventory count observed in its verification report: `520`.
- Chapter 10B final test status recorded in its README: `49 passed`.

## Work Completed So Far

### Planning Event 000 - WorkPlan And Path Creation

WorkPlan reference:

- `WorkPlan.md` source authority.
- `WorkPlan.md` mission.
- `WorkPlan.md` six-phase implementation contract.
- `WorkPlan.md` Path update protocol.

Files created:

```text
WorkPlan.md
Path.md
```

Temporary files removed:

```text
tmp/pdfs/
```

Code produced:

- None.

Benchmarks run:

- None.

Model training:

- None.
- No Chapter 11B model training was performed.
- No upstream model reconstruction was performed.

Verification performed:

- Verified that the primary Chapter 11B PDF defines six phases:
  - registry,
  - clean experiments,
  - metric aggregation,
  - figures and tables,
  - reports,
  - artifact and reproducibility verification.
- Verified that the Research Bible defines Chapter 11 as systematic governance ablation.
- Verified that the formal MAVS definition requires preserving all-specialists-speak behavior and exposing governance trace fields.
- Verified that Chapter 10B is the correct upstream robustness foundation for Chapter 11B.
- Verified that Chapter 10B completed artifacts include the datasets, systems, corruption families, metrics, reports, and verification gates that Chapter 11B should import and ablate over.

Deviation from WorkPlan:

- None for planning.
- Implementation phases have not started.

Follow-up required:

- Phase 2 must not start until the current Phase 1 registry hash remains locked: `68d55e369e927c5587b33bc3a7b36b474da272b9833b03451105575101222591`.
- Phase 2 must use `results/ch10b_import/ch10b_import_manifest.json` as the imported Chapter 10B foundation contract.
- Phase 2 must not change `configs/ablations/ablation_registry.yaml` unless a new registry version is deliberately created before experiment execution.

### Phase 1 Event 001 - Foundation Import And Registry Lock Implementation

WorkPlan reference:

- `WorkPlan.md` Phase 1 - Foundation Import And Ablation Registry.
- `WorkPlan.md` Phase 1 files and directories to create.
- `WorkPlan.md` Phase 1 code to produce.
- `WorkPlan.md` Phase 1 no-training and acceptance criteria.

Repository setup:

- Initialized a local git repository in `C:\Users\Saif malik\MAVS-Ch11B`.
- Added remote `origin` as `https://github.com/MAVS-RESEARCH/MAVS-Chapter-11B.git`.
- No commit or push was performed.

Files and directories created:

```text
.gitignore
README.md
pyproject.toml
configs/ch10b_import/source.yaml
configs/ablations/ablation_registry.yaml
configs/ablations/ablation_defaults.yaml
configs/experiments/experiment_matrix.yaml
external/ch10b/.gitkeep
results/ch10b_import/.gitkeep
results/ch10b_import/ch10b_import_manifest.json
results/ch10b_import/ch10b_import_report.md
results/ablation_registry/.gitkeep
results/ablation_registry/ablation_registry_locked.yaml
results/ablation_registry/ablation_registry_manifest.json
src/mavs_ch11b/__init__.py
src/mavs_ch11b/console.py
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
tests/test_ch10b_import_contract.py
tests/test_ablation_registry_complete.py
tests/test_ablation_registry_hash_locked.py
tests/test_ablation_allowed_fields.py
tests/test_no_retraining_guard.py
tests/test_no_result_dependent_registry_changes.py
```

Supplemental instrumentation file:

- `src/mavs_ch11b/console.py` was added to satisfy the user requirement that operational steps use `console.log(...)`. It is not an additional research scope item and does not change the Phase 1 contract.

Code produced and WorkPlan mapping:

- Chapter 10B source locator:
  - `src/mavs_ch11b/adapters/ch10b_source.py`
  - Supports default root `C:\Users\Saif malik\MAVS-Ch10B`, environment override `MAVS_CH10B_ROOT`, and config override in `configs/ch10b_import/source.yaml`.
- Chapter 10B import validator:
  - `src/mavs_ch11b/verification/import_audit.py`
  - Checks Chapter 10B git commit, remote URL, required files, verification report pass status, artifact inventory hashes, stress run manifests, metric manifests, corruption grid manifest, trace indexes, and sample Pure MAVS-GC trace fields.
- Canonical hashing:
  - `src/mavs_ch11b/verification/hash_utils.py`
  - Provides SHA-256 file hashing and deterministic JSON hashing.
- Ablation specification:
  - `src/mavs_ch11b/ablations/spec.py`
  - Implements `AblationSpec` with required field validation, governance-only allowed fields, and immutable forbidden fields.
- Registry loading and locking:
  - `src/mavs_ch11b/ablations/registry.py`
  - Loads YAML registry, validates all 16 required ablations, computes per-ablation config hashes, writes locked registry and manifest.
- Governance-only transform boundaries:
  - `src/mavs_ch11b/ablations/transforms.py`
  - Applies declared Phase 1 transform prototypes only to governance fields and rejects immutable field changes.
- Scripts:
  - `scripts/import_ch10b_foundation.py`
  - `scripts/build_ablation_registry.py`
- Tests:
  - Six test files, seven tests total, covering import contract, registry completeness, registry hash lock, allowed-field enforcement, no retraining, and no result-dependent registry changes.

Commands run:

```powershell
git init
git remote add origin https://github.com/MAVS-RESEARCH/MAVS-Chapter-11B.git
py scripts/import_ch10b_foundation.py
py scripts/build_ablation_registry.py
py -m pytest
```

Runtime note:

- The bundled Codex Python did not have `PyYAML` available for this workspace.
- The system Python used by Chapter 10B-compatible tooling was used: `C:\Users\Saif malik\AppData\Local\Programs\Python\Python313\python.exe`.
- Verified available runtime packages during execution: `PyYAML 6.0.2`, `numpy 2.3.4`.

Import evidence:

- Chapter 10B root: `C:\Users\Saif malik\MAVS-Ch10B`.
- Chapter 10B remote: `https://github.com/MAVS-RESEARCH/MAVS-Ch10B.git`.
- Chapter 10B git commit recorded in manifest: `6411af5b029de4216a5506beabd3ddf7182df4d9`.
- Chapter 10B verification status: `pass`.
- Chapter 10B artifact inventory path: `C:\Users\Saif malik\MAVS-Ch10B\results\reports\artifact_inventory.json`.
- Chapter 10B artifact inventory SHA-256: `932c1fe7871c1fd07361544a8b883284b217e83ee092b2daf53219bee9c14d31`.
- Artifact inventory total: `520`.
- Artifact inventory checked: `520`.
- Artifact inventory mismatches: `0`.
- Artifact inventory missing: `0`.
- Required files missing: `0`.
- Locked metric rows imported from Chapter 10B manifest: `7200`.
- Audit metric rows imported from Chapter 10B manifest: `7200`.
- Locked stress system run count imported from Chapter 10B manifest: `7200`.
- Audit stress system run count imported from Chapter 10B manifest: `7200`.
- Locked governance trace artifact count: `2880`.
- Audit governance trace artifact count: `2880`.
- Chapter 10B corruption definition count: `2880`.
- Chapter 10B datasets imported by manifest:
  - `breast_cancer_wisconsin`
  - `adult_income`
  - `credit_card_fraud`
  - `bank_marketing`
- Chapter 10B corruption families imported by manifest:
  - `feature_noise`
  - `missing_features`
  - `random_feature_deletion`
  - `label_noise`
  - `confidence_distortion`
  - `adversarial_confidence_inflation`
  - `distribution_shift`
  - `synthetic_sensor_failure`
  - `specialist_failure`
- Chapter 10B corruption levels imported by manifest:
  - `0.0`
  - `0.05`
  - `0.1`
  - `0.2`
  - `0.4`
  - `0.6`
  - `0.8`
  - `1.0`
- Required Pure MAVS-GC sample trace fields verified:
  - `r`
  - `w`
  - `z`
  - `a`
  - `m`
  - `theta`
  - `R`
  - `decision`
  - `hard_veto`

Registry evidence:

- Source registry: `configs/ablations/ablation_registry.yaml`.
- Locked registry: `results/ablation_registry/ablation_registry_locked.yaml`.
- Registry manifest: `results/ablation_registry/ablation_registry_manifest.json`.
- Ablation count: `16`.
- Registry hash: `68d55e369e927c5587b33bc3a7b36b474da272b9833b03451105575101222591`.
- Source registry SHA-256: `44d07aa99f269fb5f2e3e84e0b8ce44660ea75676cce1a8f431896b725c7c402`.
- Locked registry SHA-256: `2260c12f419b48a62a08184c224e418ada6246562f6e20f8f6521712765e20e5`.
- Registry manifest records:
  - `locked_before_execution: true`
  - `result_dependent_inputs: []`
  - `no_post_hoc_tuning: true`

Generated artifact hashes:

```text
results/ch10b_import/ch10b_import_manifest.json
sha256: 3cc0a1378ee4a87cceaadcc4f09d4c1f60954b49a92930e7e0a4cfffa50b236a

results/ch10b_import/ch10b_import_report.md
sha256: ccfcc528f668d64fbda2940ace8844a1a72f4895a21dae6dd9f9ed925b36f11d

results/ablation_registry/ablation_registry_manifest.json
sha256: 585d5debfdac215a94b3b0e86a343bd17fe70dbc25c0f092ca2fa5459c815ea4

results/ablation_registry/ablation_registry_locked.yaml
sha256: 2260c12f419b48a62a08184c224e418ada6246562f6e20f8f6521712765e20e5
```

Test output:

```text
py -m pytest
collected 7 items
tests\test_ablation_allowed_fields.py .                                  [ 14%]
tests\test_ablation_registry_complete.py .                               [ 28%]
tests\test_ablation_registry_hash_locked.py .                            [ 42%]
tests\test_ch10b_import_contract.py .                                    [ 57%]
tests\test_no_result_dependent_registry_changes.py .                     [ 71%]
tests\test_no_retraining_guard.py ..                                     [100%]
7 passed in 1.90s
```

Stress test evidence:

Stress probe performed these checks:

- Repeated Chapter 10B import audit twice.
- Repeated ablation registry lock twice.
- Verified deterministic hashes for:
  - `results/ch10b_import/ch10b_import_manifest.json`
  - `results/ablation_registry/ablation_registry_manifest.json`
  - `results/ablation_registry/ablation_registry_locked.yaml`
- Verified missing required ablation fails closed.
- Verified forbidden field `labels` in `allowed_fields_changed` fails closed.
- Verified all governance transform prototypes preserve immutable fields:
  - `input_features`
  - `labels`
  - `train_split`
  - `test_split`
  - `specialist_scores`
  - `specialist_checkpoints`
  - `corruption_definitions`
  - `metric_definitions`
  - `random_seeds`

Stress probe output summary:

```text
stress_cycle=1 audit_pass=True registry_hash=68d55e369e927c5587b33bc3a7b36b474da272b9833b03451105575101222591
stress_cycle=2 audit_pass=True registry_hash=68d55e369e927c5587b33bc3a7b36b474da272b9833b03451105575101222591
deterministic_manifest_hashes=pass
missing_ablation_guard=pass message=Registry is missing required ablations: ['ABL-015']
forbidden_field_guard=pass message=ABL-001 changes non-governance fields: ['labels']
transform_boundary_stress=pass
```

Model training:

- No Chapter 11B model training was performed.
- No upstream model reconstruction was performed.
- No Chapter 11B model artifacts were created.
- `tests/test_no_retraining_guard.py` passed and found no local checkpoint/model artifacts or training entrypoints.

Console instrumentation inventory:

| ID | Comment line | Statement line | Comment present |
| --- | ---: | ---: | --- |
| `PHASE1-LOG-001` | `src/mavs_ch11b/adapters/ch10b_source.py:18` | `src/mavs_ch11b/adapters/ch10b_source.py:19` | `Load the configured Chapter 10B source contract.` |
| `PHASE1-LOG-002` | `src/mavs_ch11b/adapters/ch10b_source.py:33` | `src/mavs_ch11b/adapters/ch10b_source.py:34` | `Resolve the Chapter 10B source root before import validation.` |
| `PHASE1-LOG-003` | `src/mavs_ch11b/adapters/ch10b_source.py:39` | `src/mavs_ch11b/adapters/ch10b_source.py:40` | `Read the upstream Chapter 10B git commit for immutable provenance.` |
| `PHASE1-LOG-004` | `src/mavs_ch11b/verification/import_audit.py:63` | `src/mavs_ch11b/verification/import_audit.py:64` | `Hash-check every artifact listed in the Chapter 10B inventory.` |
| `PHASE1-LOG-005` | `src/mavs_ch11b/verification/import_audit.py:81` | `src/mavs_ch11b/verification/import_audit.py:82` | `Verify the required Chapter 10B files named by the WorkPlan.` |
| `PHASE1-LOG-006` | `src/mavs_ch11b/verification/import_audit.py:158` | `src/mavs_ch11b/verification/import_audit.py:159` | `Inspect a Pure MAVS-GC trace sample for formal MAVS governance fields.` |
| `PHASE1-LOG-007` | `src/mavs_ch11b/verification/import_audit.py:190` | `src/mavs_ch11b/verification/import_audit.py:191` | `Start immutable Chapter 10B foundation audit.` |
| `PHASE1-LOG-008` | `src/mavs_ch11b/verification/import_audit.py:243` | `src/mavs_ch11b/verification/import_audit.py:244` | `Complete the Chapter 10B foundation audit and record pass status.` |
| `PHASE1-LOG-009` | `src/mavs_ch11b/ablations/registry.py:36` | `src/mavs_ch11b/ablations/registry.py:37` | `Load the pre-execution Chapter 11B ablation registry.` |
| `PHASE1-LOG-010` | `src/mavs_ch11b/ablations/registry.py:66` | `src/mavs_ch11b/ablations/registry.py:67` | `Compute per-ablation config hashes before writing the locked registry.` |
| `PHASE1-LOG-011` | `src/mavs_ch11b/ablations/registry.py:100` | `src/mavs_ch11b/ablations/registry.py:101` | `Write the locked ablation registry and manifest.` |
| `PHASE1-LOG-012` | `src/mavs_ch11b/cli.py:25` | `src/mavs_ch11b/cli.py:26` | `CLI completed the Chapter 10B import command.` |
| `PHASE1-LOG-013` | `src/mavs_ch11b/cli.py:30` | `src/mavs_ch11b/cli.py:31` | `CLI completed the ablation registry lock command.` |
| `PHASE1-LOG-014` | `scripts/import_ch10b_foundation.py:41` | `scripts/import_ch10b_foundation.py:42` | `Begin the standalone Chapter 10B foundation import script.` |
| `PHASE1-LOG-015` | `scripts/import_ch10b_foundation.py:50` | `scripts/import_ch10b_foundation.py:51` | `Finish the standalone Chapter 10B foundation import script.` |
| `PHASE1-LOG-016` | `scripts/build_ablation_registry.py:16` | `scripts/build_ablation_registry.py:17` | `Begin the standalone ablation registry lock script.` |
| `PHASE1-LOG-017` | `scripts/build_ablation_registry.py:19` | `scripts/build_ablation_registry.py:20` | `Finish the standalone ablation registry lock script.` |

The console emitter itself is at `src/mavs_ch11b/console.py:24` and prints structured messages prefixed with `console.log`.

Deviation from WorkPlan:

- No research-scope deviation.
- Added `src/mavs_ch11b/console.py` only to satisfy the user's explicit instrumentation requirement.
- Initialized a local git repository because planning had recorded that the workspace was not yet a repository and implementation had begun.

WorkPlan compliance:

- Phase 1 follows `WorkPlan.md`.
- Chapter 10B source was found.
- Chapter 10B verification report was found and marked `pass`.
- Chapter 10B artifact inventory was hash-verified.
- All minimum ablations are present.
- Every ablation has allowed and forbidden field declarations.
- Registry manifest and hash were written.
- No local training artifacts were created.
- Tests for import, registry completeness, registry hash lock, no-retraining, no result-dependent registry changes, and allowed fields passed.
- `Path.md` now records source review, Chapter 10B import status, registry hash, files created, tests run, stress tests, artifact hashes, console instrumentation lines, and deviations.

### Phase 1 Event 002 - Repeat Request Revalidation

Date: 2026-06-25.

Purpose:

- The user repeated the instruction to begin Phase 1.
- Phase 1 was already implemented, so the current action was a direct revalidation of the implemented Phase 1 contract.
- No new research scope was added.
- No ablation experiments were executed.

Commands rerun:

```powershell
py scripts/import_ch10b_foundation.py
py scripts/build_ablation_registry.py
py -m pytest
```

Script rerun evidence:

- `scripts/import_ch10b_foundation.py` exited with code `0`.
- `scripts/build_ablation_registry.py` exited with code `0`.
- Import audit result remained `passed: true`.
- Registry hash remained `68d55e369e927c5587b33bc3a7b36b474da272b9833b03451105575101222591`.

Test rerun output:

```text
py -m pytest
collected 7 items
tests\test_ablation_allowed_fields.py .                                  [ 14%]
tests\test_ablation_registry_complete.py .                               [ 28%]
tests\test_ablation_registry_hash_locked.py .                            [ 42%]
tests\test_ch10b_import_contract.py .                                    [ 57%]
tests\test_no_result_dependent_registry_changes.py .                     [ 71%]
tests\test_no_retraining_guard.py ..                                     [100%]
7 passed in 1.84s
```

Stress rerun evidence:

```text
stress_cycle=1 audit_pass=True registry_hash=68d55e369e927c5587b33bc3a7b36b474da272b9833b03451105575101222591
stress_cycle=2 audit_pass=True registry_hash=68d55e369e927c5587b33bc3a7b36b474da272b9833b03451105575101222591
deterministic_manifest_hashes=pass
missing_ablation_guard=pass message=Registry is missing required ablations: ['ABL-015']
forbidden_field_guard=pass message=ABL-001 changes non-governance fields: ['labels']
transform_boundary_stress=pass
```

Current generated artifact hashes after revalidation:

```text
results/ch10b_import/ch10b_import_manifest.json
sha256: 3cc0a1378ee4a87cceaadcc4f09d4c1f60954b49a92930e7e0a4cfffa50b236a

results/ch10b_import/ch10b_import_report.md
sha256: ccfcc528f668d64fbda2940ace8844a1a72f4895a21dae6dd9f9ed925b36f11d

results/ablation_registry/ablation_registry_manifest.json
sha256: 585d5debfdac215a94b3b0e86a343bd17fe70dbc25c0f092ca2fa5459c815ea4

results/ablation_registry/ablation_registry_locked.yaml
sha256: 2260c12f419b48a62a08184c224e418ada6246562f6e20f8f6521712765e20e5
```

Console instrumentation revalidated:

- `PHASE1-LOG-001` through `PHASE1-LOG-017` were observed again during script and stress reruns.
- The source line inventory remains the same as recorded in Phase 1 Event 001.
- The console emitter remains `src/mavs_ch11b/console.py:24`.

Model training:

- No Chapter 11B model training was performed.
- No upstream model reconstruction was performed.
- No local model artifacts were created.

WorkPlan compliance after repeat request:

- Phase 1 remains complete and compliant.
- The revalidation did not alter the registry hash.
- The revalidation did not introduce result-dependent registry changes.
- The revalidation did not execute Phase 2 experiments.

### Phase 2 Event 001 - Controlled Clean And Robustness Ablation Matrices

Date: 2026-06-25.

WorkPlan reference:

- `WorkPlan.md` Phase 2 - Controlled Clean And Robustness Ablation Experiments.
- `WorkPlan.md` Phase 2 files and directories to create.
- `WorkPlan.md` Phase 2 code to produce.
- `WorkPlan.md` Phase 2 model training and benchmarking rule.
- `WorkPlan.md` Phase 2 acceptance criteria.

Files and directories created:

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
tests/phase2_utils.py
tests/test_clean_ablation_matrix_complete.py
tests/test_corruption_ablation_matrix_complete.py
tests/test_locked_audit_separation.py
tests/test_identical_inputs_across_ablation_variants.py
tests/test_identical_corruptions_across_ablation_variants.py
tests/test_no_tuning_guard.py
tests/test_all_specialists_still_speak.py
tests/test_ablation_transform_boundaries.py
```

Files modified:

```text
.gitignore
Path.md
```

Generated Phase 2 artifacts:

```text
results/experiment_runs/locked_clean/locked_clean_ablation_rows.csv
results/experiment_runs/locked_clean/locked_clean_trace_index.csv
results/experiment_runs/locked_clean/locked_clean_run_manifests.jsonl
results/experiment_runs/locked_clean/locked_clean_manifest.json
results/experiment_runs/audit_clean/audit_clean_ablation_rows.csv
results/experiment_runs/audit_clean/audit_clean_trace_index.csv
results/experiment_runs/audit_clean/audit_clean_run_manifests.jsonl
results/experiment_runs/audit_clean/audit_clean_manifest.json
results/experiment_runs/locked_corruption/locked_corruption_ablation_rows.csv
results/experiment_runs/locked_corruption/locked_corruption_trace_index.csv
results/experiment_runs/locked_corruption/locked_corruption_run_manifests.jsonl
results/experiment_runs/locked_corruption/locked_corruption_manifest.json
results/experiment_runs/audit_corruption/audit_corruption_ablation_rows.csv
results/experiment_runs/audit_corruption/audit_corruption_trace_index.csv
results/experiment_runs/audit_corruption/audit_corruption_run_manifests.jsonl
results/experiment_runs/audit_corruption/audit_corruption_manifest.json
```

Code produced and WorkPlan mapping:

- `GovernanceState` record:
  - Implemented in `src/mavs_ch11b/experiments/governance_state.py`.
  - Contains `r`, `w`, `z`, `a`, `m`, `theta`, `R`, `decision`, `rejection`, `hard_veto`, and `trace_metadata`.
  - Includes a `from_npz` loader that verifies required MAVS-GC trace fields.
- Chapter 10B runner adapter:
  - Implemented in `src/mavs_ch11b/adapters/ch10b_runner.py`.
  - Reads frozen Chapter 10B prediction and trace indexes.
  - Writes deterministic Phase 2 CSV artifacts.
- Matrix config and coverage:
  - Implemented in `src/mavs_ch11b/experiments/matrix.py`.
  - Loads four matrix configs and the locked Phase 1 ablation registry.
  - Builds coverage summaries for datasets, systems, ablations, corruption families, levels, seeds, splits, and specialist compositions.
- Matrix runner:
  - Implemented in `src/mavs_ch11b/experiments/runner.py`.
  - Builds baseline-control rows from frozen Chapter 10B prediction rows.
  - Builds full Pure MAVS-GC and ablated rows from frozen Pure MAVS-GC trace rows.
  - Records Chapter 10B import hash, registry hash, experiment config hash, split, seed, specialist composition, system, ablation, corruption family, corruption level, and output hashes.
  - Writes the required row CSV, trace index CSV, run manifest JSONL, and matrix manifest JSON for each mode.
- Trace execution hashes:
  - Implemented in `src/mavs_ch11b/experiments/trace_writer.py`.
  - Writes deterministic `transform_execution_hash`, `phase2_trace_schema_hash`, and `phase2_row_hash`.
  - Phase 2 records transformed governance state as hash-indexed rows and trace indexes rather than duplicating large NPZ trace payloads. The WorkPlan requires rows, trace indexes, run manifests, and matrix manifests; it does not require heavy materialized NPZ traces in Phase 2.
- Immutable run manifests:
  - Implemented in `src/mavs_ch11b/experiments/run_manifest.py`.
  - Writes one JSONL record per matrix row with the WorkPlan-required dimensions and hashes.
- Scripts:
  - Implemented all four Phase 2 scripts named in `WorkPlan.md`.
- Tests:
  - Added tests for matrix completeness, corruption completeness, locked/audit separation, identical input hashes, identical corruption hashes, no-tuning guard, all-specialists-speak, and ablation transform boundaries.

Commands run:

```powershell
py scripts/run_locked_clean_ablation_matrix.py
py scripts/run_audit_clean_ablation_matrix.py
py scripts/run_locked_corruption_ablation_matrix.py
py scripts/run_audit_corruption_ablation_matrix.py
py -m pytest
```

Matrix execution evidence:

| Matrix | Rows | Trace index rows | Run manifest records | Registry entries | Baseline controls | Corruption families | Levels |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `locked_clean_ablation_matrix_v1` | `3600` | `3600` | `3600` | `16` | `4` | `9` | `0.0` |
| `audit_clean_ablation_matrix_v1` | `3600` | `3600` | `3600` | `16` | `4` | `9` | `0.0` |
| `locked_corruption_ablation_matrix_v1` | `28800` | `28800` | `28800` | `16` | `4` | `9` | `0.0,0.05,0.1,0.2,0.4,0.6,0.8,1.0` |
| `audit_corruption_ablation_matrix_v1` | `28800` | `28800` | `28800` | `16` | `4` | `9` | `0.0,0.05,0.1,0.2,0.4,0.6,0.8,1.0` |

Coverage evidence:

- Full Pure MAVS-GC is represented by `FULL-000`.
- Every registered ablation is represented:
  - `ABL-001`
  - `ABL-002`
  - `ABL-003`
  - `ABL-004`
  - `ABL-005`
  - `ABL-006`
  - `ABL-007`
  - `ABL-008`
  - `ABL-009`
  - `ABL-010`
  - `ABL-011`
  - `ABL-012`
  - `ABL-013`
  - `ABL-014`
  - `ABL-015`
- Chapter 10B baseline controls are represented:
  - `CONTROL-single_model`
  - `CONTROL-mean_ensemble`
  - `CONTROL-static_weighted_ensemble`
  - `CONTROL-veto_mavs`
- Chapter 10B datasets are represented:
  - `breast_cancer_wisconsin`
  - `adult_income`
  - `credit_card_fraud`
  - `bank_marketing`
- Chapter 10B corruption families are represented:
  - `feature_noise`
  - `missing_features`
  - `random_feature_deletion`
  - `label_noise`
  - `confidence_distortion`
  - `adversarial_confidence_inflation`
  - `distribution_shift`
  - `synthetic_sensor_failure`
  - `specialist_failure`
- Specialist failure is present in both corruption matrices.
- High-corruption levels `0.6`, `0.8`, and `1.0` are present in both corruption matrices.
- Specialist composition is preserved as `random_forest|gradient_boosted_trees|mlp`.
- Specialist count is preserved as `3`.
- Locked and audit outputs are written to separate directories and have separate split labels.

Generated artifact hashes:

```text
results/experiment_runs/locked_clean/locked_clean_manifest.json
sha256: f59fc52d26abdf8aeafae0615eb4f9f0e6ae08e5b92b34ea9ceffa8a0baca0f8
results/experiment_runs/locked_clean/locked_clean_ablation_rows.csv
sha256: 4989b76f131edfb1d0961b98754bd502984445bc52997ff9b4d51a2962eae967
results/experiment_runs/locked_clean/locked_clean_trace_index.csv
sha256: 75e027e1b9233ec95028363d2b399c6e5cbe0afdfda2755c4f63b1bf237b5c8f
results/experiment_runs/locked_clean/locked_clean_run_manifests.jsonl
sha256: ca23d614fd5f10eaf1da832cab3f85634aa8476f5417524410eef372283389dd

results/experiment_runs/audit_clean/audit_clean_manifest.json
sha256: d010be09cd541f98ffc5a35c38537cd688baa4cfa1aaec9c9b6e2c9c55faf996
results/experiment_runs/audit_clean/audit_clean_ablation_rows.csv
sha256: e3bad0c2e0c158bb26179dffd87b231bc47c35921e09ff9783dcc9a74ae0692c
results/experiment_runs/audit_clean/audit_clean_trace_index.csv
sha256: 1f409fb9b1f3c61257a4c35b7b6eb9f01e1c07e665220a7c30f72cf069e7d0dd
results/experiment_runs/audit_clean/audit_clean_run_manifests.jsonl
sha256: efc7e026711f4a42f8dab84bafccf8153b2eccca5bee44e7538f1208981d41dd

results/experiment_runs/locked_corruption/locked_corruption_manifest.json
sha256: 8c51d4ec19c84f2e42d21456df604db494a1d0c1cedb081c6130ae2157780420
results/experiment_runs/locked_corruption/locked_corruption_ablation_rows.csv
sha256: 86fec2d94c3d1963d9ad7e640a920a6d6b14eee307670184fd5c3fac91721e8c
results/experiment_runs/locked_corruption/locked_corruption_trace_index.csv
sha256: f1c644e66f8ea458f9cafe86160bad6c2babc26dc35a9dd8a7717e1d8d933181
results/experiment_runs/locked_corruption/locked_corruption_run_manifests.jsonl
sha256: 7ddccb3937a44a56ca49188d5b4fbcf2da5ccad61224ddce7cef5a26f41be32c

results/experiment_runs/audit_corruption/audit_corruption_manifest.json
sha256: 47fba6f8ddeb2d026fe4577782ffaf81cc1cc2975b984021ab6c0329ac5b3602
results/experiment_runs/audit_corruption/audit_corruption_ablation_rows.csv
sha256: 6bb012f6c7d925593fb4acb047bf467ac7e0df4d575c40197d5f6410910ca827
results/experiment_runs/audit_corruption/audit_corruption_trace_index.csv
sha256: 8a84d0c7163ea7e58cc0370b6f69e044dc759479cd996b39e35701eab3d1aa03
results/experiment_runs/audit_corruption/audit_corruption_run_manifests.jsonl
sha256: 1aaf6183f93519119329a905042606d081811cd138db6e641cbe55a53150eaea
```

Test output:

```text
py -m pytest
collected 19 items
tests\test_ablation_allowed_fields.py .                                  [  5%]
tests\test_ablation_registry_complete.py .                               [ 10%]
tests\test_ablation_registry_hash_locked.py .                            [ 15%]
tests\test_ablation_transform_boundaries.py ..                           [ 26%]
tests\test_all_specialists_still_speak.py .                              [ 31%]
tests\test_ch10b_import_contract.py .                                    [ 36%]
tests\test_clean_ablation_matrix_complete.py .                           [ 42%]
tests\test_corruption_ablation_matrix_complete.py .                      [ 47%]
tests\test_identical_corruptions_across_ablation_variants.py .           [ 52%]
tests\test_identical_inputs_across_ablation_variants.py .                [ 57%]
tests\test_locked_audit_separation.py ..                                 [ 68%]
tests\test_no_result_dependent_registry_changes.py .                     [ 73%]
tests\test_no_retraining_guard.py ..                                     [ 84%]
tests\test_no_tuning_guard.py ...                                        [100%]
19 passed in 10.90s
```

Stress test evidence:

The Phase 2 stress probe reran all four matrices and compared hashes before and after rerun.

```text
stress_matrix=locked_clean_ablation_matrix_v1 rows=3600 trace_rows=3600 registry_hash=68d55e369e927c5587b33bc3a7b36b474da272b9833b03451105575101222591
stress_matrix=audit_clean_ablation_matrix_v1 rows=3600 trace_rows=3600 registry_hash=68d55e369e927c5587b33bc3a7b36b474da272b9833b03451105575101222591
stress_matrix=locked_corruption_ablation_matrix_v1 rows=28800 trace_rows=28800 registry_hash=68d55e369e927c5587b33bc3a7b36b474da272b9833b03451105575101222591
stress_matrix=audit_corruption_ablation_matrix_v1 rows=28800 trace_rows=28800 registry_hash=68d55e369e927c5587b33bc3a7b36b474da272b9833b03451105575101222591
phase2_deterministic_output_hashes=pass
phase2_pairing_guard=pass matrix=locked_clean_ablation_matrix_v1 groups=180
phase2_pairing_guard=pass matrix=audit_clean_ablation_matrix_v1 groups=180
phase2_pairing_guard=pass matrix=locked_corruption_ablation_matrix_v1 groups=1440
phase2_pairing_guard=pass matrix=audit_corruption_ablation_matrix_v1 groups=1440
phase2_stress_probe=pass
```

Model training:

- No Chapter 11B model training was performed.
- No upstream model reconstruction was performed.
- No local model artifacts were created.
- Phase 2 uses only frozen Chapter 10B indexes and trace hashes.
- Phase 2 configs contain `no_training_allowed: true` and `no_tuning_allowed: true`.
- The no-training and no-tuning tests passed.

Console instrumentation inventory:

| ID | Comment line | Statement line | Comment present |
| --- | ---: | ---: | --- |
| `PHASE2-LOG-001` | `src/mavs_ch11b/adapters/ch10b_runner.py:14` | `src/mavs_ch11b/adapters/ch10b_runner.py:15` | `Load a frozen Chapter 10B CSV index for Phase 2 execution.` |
| `PHASE2-LOG-002` | `src/mavs_ch11b/adapters/ch10b_runner.py:21` | `src/mavs_ch11b/adapters/ch10b_runner.py:22` | `Write a deterministic Phase 2 CSV artifact.` |
| `PHASE2-LOG-003` | `src/mavs_ch11b/experiments/matrix.py:17` | `src/mavs_ch11b/experiments/matrix.py:18` | `Load a Phase 2 ablation matrix configuration.` |
| `PHASE2-LOG-004` | `src/mavs_ch11b/experiments/matrix.py:26` | `src/mavs_ch11b/experiments/matrix.py:27` | `Load the locked Phase 1 ablation registry for matrix execution.` |
| `PHASE2-LOG-005` | `src/mavs_ch11b/experiments/runner.py:99` | `src/mavs_ch11b/experiments/runner.py:100` | `Start execution of one Phase 2 ablation matrix.` |
| `PHASE2-LOG-006` | `src/mavs_ch11b/experiments/runner.py:114` | `src/mavs_ch11b/experiments/runner.py:115` | `Build baseline-control rows from frozen Chapter 10B prediction outputs.` |
| `PHASE2-LOG-007` | `src/mavs_ch11b/experiments/runner.py:121` | `src/mavs_ch11b/experiments/runner.py:122` | `Build ablation rows from Pure MAVS-GC governance traces.` |
| `PHASE2-LOG-008` | `src/mavs_ch11b/experiments/runner.py:158` | `src/mavs_ch11b/experiments/runner.py:159` | `Complete one Phase 2 ablation matrix and record output hashes.` |
| `PHASE2-LOG-009` | `scripts/run_locked_clean_ablation_matrix.py:16` | `scripts/run_locked_clean_ablation_matrix.py:17` | `Begin the locked clean ablation matrix script.` |
| `PHASE2-LOG-010` | `scripts/run_locked_clean_ablation_matrix.py:19` | `scripts/run_locked_clean_ablation_matrix.py:20` | `Finish the locked clean ablation matrix script.` |
| `PHASE2-LOG-011` | `scripts/run_audit_clean_ablation_matrix.py:16` | `scripts/run_audit_clean_ablation_matrix.py:17` | `Begin the audit clean ablation matrix script.` |
| `PHASE2-LOG-012` | `scripts/run_audit_clean_ablation_matrix.py:19` | `scripts/run_audit_clean_ablation_matrix.py:20` | `Finish the audit clean ablation matrix script.` |
| `PHASE2-LOG-013` | `scripts/run_locked_corruption_ablation_matrix.py:16` | `scripts/run_locked_corruption_ablation_matrix.py:17` | `Begin the locked corruption ablation matrix script.` |
| `PHASE2-LOG-014` | `scripts/run_locked_corruption_ablation_matrix.py:19` | `scripts/run_locked_corruption_ablation_matrix.py:20` | `Finish the locked corruption ablation matrix script.` |
| `PHASE2-LOG-015` | `scripts/run_audit_corruption_ablation_matrix.py:16` | `scripts/run_audit_corruption_ablation_matrix.py:17` | `Begin the audit corruption ablation matrix script.` |
| `PHASE2-LOG-016` | `scripts/run_audit_corruption_ablation_matrix.py:19` | `scripts/run_audit_corruption_ablation_matrix.py:20` | `Finish the audit corruption ablation matrix script.` |

Deviation from WorkPlan:

- No research-scope deviation.
- Phase 2 writes hash-indexed transformed-state rows and trace indexes rather than materialized duplicate NPZ traces. This follows the listed Phase 2 outputs and avoids duplicating large upstream trace payloads before Phase 3 metric aggregation.

WorkPlan compliance:

- Full Pure MAVS-GC and every registered ablation are executed into the Phase 2 matrices.
- Chapter 10B baseline controls are included as external references.
- Clean and corruption matrices are complete.
- Locked and audit outputs are separate.
- Every ablation row uses identical upstream inputs, scores, specialist composition, and corruption hashes as its paired full-system row.
- No training protocol, split, seed, corruption, metric, or threshold tuning change was made after registry lock.
- All run manifests and trace indexes are hashed.
- Tests for matrix completeness, input identity, corruption identity, no tuning, all-specialists-speak, and transform boundaries pass.

## Phase Tracking

## Phase 1 - Foundation Import And Ablation Registry

Status: complete.

Planned scope:

- Create the Python package scaffold.
- Import the completed Chapter 10B foundation.
- Verify Chapter 10B source, artifacts, reports, manifests, and hashes.
- Build and hash-lock the complete ablation registry.

Files expected from WorkPlan:

- `pyproject.toml`
- `README.md`
- `.gitignore`
- `configs/ch10b_import/source.yaml`
- `configs/ablations/ablation_registry.yaml`
- `configs/ablations/ablation_defaults.yaml`
- `configs/experiments/experiment_matrix.yaml`
- `external/ch10b/.gitkeep`
- `src/mavs_ch11b/...`
- `scripts/import_ch10b_foundation.py`
- `scripts/build_ablation_registry.py`
- Phase 1 tests.

Implementation evidence:

- Implemented in Phase 1 Event 001.
- Import manifest: `results/ch10b_import/ch10b_import_manifest.json`.
- Import report: `results/ch10b_import/ch10b_import_report.md`.
- Locked registry: `results/ablation_registry/ablation_registry_locked.yaml`.
- Registry manifest: `results/ablation_registry/ablation_registry_manifest.json`.
- Registry hash: `68d55e369e927c5587b33bc3a7b36b474da272b9833b03451105575101222591`.

Tests:

- `py -m pytest`
- Result: `7 passed in 1.90s`.

Benchmark evidence:

- No Chapter 11B ablation benchmarks were expected or run in Phase 1.
- Chapter 10B upstream benchmark foundation was imported and verified:
  - `520` upstream inventory artifacts checked.
  - `0` inventory mismatches.
  - `0` inventory missing.
  - `7200` locked metric rows recorded from upstream manifest.
  - `7200` audit metric rows recorded from upstream manifest.
  - `2880` locked governance trace artifacts recorded from upstream manifest.
  - `2880` audit governance trace artifacts recorded from upstream manifest.

Model training status:

- No Chapter 11B model training was performed.
- No upstream model reconstruction was performed.
- No local model artifacts were created.

WorkPlan compliance:

- Complete and compliant.
- Supplemental `src/mavs_ch11b/console.py` exists only for the user-requested `console.log` instrumentation.

## Phase 2 - Controlled Clean And Robustness Ablation Experiments

Status: complete.

Planned scope:

- Run clean and corruption ablation matrices.
- Keep locked and audit modes separate.
- Ensure every ablation uses identical upstream inputs and corruptions as its paired full-system run.
- Preserve all-specialists-speak behavior.

Files expected from WorkPlan:

- Clean and corruption experiment configs.
- Experiment runner modules.
- Trace writer and run manifest modules.
- Four execution scripts for locked/audit clean/corruption matrices.
- Experiment run result directories.
- Phase 2 tests.

Implementation evidence:

- Implemented in Phase 2 Event 001.
- Output manifests:
  - `results/experiment_runs/locked_clean/locked_clean_manifest.json`
  - `results/experiment_runs/audit_clean/audit_clean_manifest.json`
  - `results/experiment_runs/locked_corruption/locked_corruption_manifest.json`
  - `results/experiment_runs/audit_corruption/audit_corruption_manifest.json`
- Clean matrix row counts:
  - locked: `3600`
  - audit: `3600`
- Corruption matrix row counts:
  - locked: `28800`
  - audit: `28800`

Tests:

- `py -m pytest`
- Result: `19 passed in 10.90s`.

Benchmark evidence:

- Phase 2 produced controlled experiment indexes and manifests over frozen Chapter 10B benchmark outputs.
- No Phase 3 aggregate metrics were computed.
- Every ablation row records paired upstream input, score, corruption, trace, registry, config, and output hashes.
- Specialist-failure and high-corruption slices are present in both corruption matrices.

Model training status:

- No Chapter 11B model training was performed.
- No upstream model reconstruction was performed.
- No local model artifacts were created.

WorkPlan compliance:

- Complete and compliant.
- Phase 2 uses hash-indexed transformed-state rows and trace indexes rather than materialized duplicate NPZ traces.

## Phase 3 - Metric Aggregation And Component Contribution Scores

Status: complete.

Scope implemented:

- Compute classification, calibration, robustness, safety, stability, governance, trace, variance, confidence interval, and execution metrics.
- Compute component contribution scores against full Pure MAVS-GC using paired rows.
- Build specialist-failure and high-corruption slices.
- Keep locked clean, audit clean, locked corruption, and audit corruption metrics separated.
- Use only final Phase 2 rows, frozen Chapter 10B prediction outputs, frozen Pure MAVS-GC traces, and Chapter 10A final static-weight metadata.

Files expected from WorkPlan:

- `src/mavs_ch11b/metrics/__init__.py`
- `src/mavs_ch11b/metrics/classification.py`
- `src/mavs_ch11b/metrics/calibration.py`
- `src/mavs_ch11b/metrics/robustness.py`
- `src/mavs_ch11b/metrics/stability.py`
- `src/mavs_ch11b/metrics/governance.py`
- `src/mavs_ch11b/metrics/contribution.py`
- `src/mavs_ch11b/metrics/statistics.py`
- `scripts/build_ablation_metrics.py`
- `scripts/build_component_contribution_scores.py`
- `scripts/build_specialist_failure_slices.py`
- `scripts/build_high_corruption_slices.py`
- `results/metrics/locked_clean/.gitkeep`
- `results/metrics/audit_clean/.gitkeep`
- `results/metrics/locked_corruption/.gitkeep`
- `results/metrics/audit_corruption/.gitkeep`
- `results/metrics/contribution/.gitkeep`
- `tests/test_metric_definitions.py`
- `tests/test_calibration_metric_definitions.py`
- `tests/test_contribution_score_definitions.py`
- `tests/test_confidence_interval_definitions.py`
- `tests/test_trace_stability_definitions.py`
- `tests/test_specialist_failure_slice_required.py`
- `tests/test_high_corruption_slice_required.py`
- `.gitignore` was updated so Phase 3 metric directory sentinels and manifest JSONs are trackable while heavy generated metric CSVs remain ignored.

Implementation evidence:

- Implemented in Phase 3 Event 001.
- `classification.py` computes binary confusion counts, accuracy, precision, recall, F1, false-positive rate, false-negative rate, and rank-based AUROC when both classes are present.
- `calibration.py` computes fixed-bin expected calibration error, maximum calibration error, Brier score, and clipped negative log loss with `EPSILON = 1e-12`.
- `robustness.py` computes unsafe acceptance, rejection, failure rate, high-corruption unsafe acceptance, robustness curve area, and degradation from level-0 accuracy.
- `governance.py` reconstructs ablated governance state from frozen Pure MAVS-GC trace fields `r`, `s`, `z`, `a`, `w`, `m`, `theta`, `hard_veto`, `R`, and `decision`.
- `governance.py` uses frozen Chapter 10A governance constants:
  - severity weights: probability spread `0.30`, support disagreement `0.25`, low mean confidence `0.25`, vote disagreement `0.20`, mean entropy `0.00`;
  - threshold policy: `theta0 = 0.0`, `lambda = 0.35`, `delta = 0.0`, hard veto threshold `0.92`;
  - rebalancer: outlier penalty `0.35`, min weight `0.05`, max weight `0.90`;
  - static severity ablation constant: `0.50`;
  - soft veto threshold penalty: `0.25`.
- `ABL-004` random severity is implemented as a deterministic one-step roll of the frozen severity vector. This preserves the severity distribution, breaks row alignment, and avoids result-dependent random tuning.
- `stability.py` computes prediction, decision, consensus, governance, and trace stability against the paired `FULL-000` reference state.
- `statistics.py` computes deterministic paired-style bootstrap confidence intervals with `499` resamples, seed-level variance, and run-to-run agreement.
- `contribution.py` computes every WorkPlan contribution formula against `FULL-000` using identical paired row hashes and records whether row identity was verified.
- `build_ablation_metrics.py` generated one metric table, one confidence interval table, one seed-level variance table, and one manifest for each matrix.
- `build_component_contribution_scores.py` generated paired component contribution scores and locked/audit confirmation deltas.
- `build_specialist_failure_slices.py` generated the mandatory specialist-failure stress slice.
- `build_high_corruption_slices.py` generated the mandatory corruption level `>= 0.6` stress slice.

Tests:

- `py -m py_compile src\mavs_ch11b\metrics\__init__.py src\mavs_ch11b\metrics\classification.py src\mavs_ch11b\metrics\calibration.py src\mavs_ch11b\metrics\robustness.py src\mavs_ch11b\metrics\governance.py src\mavs_ch11b\metrics\stability.py src\mavs_ch11b\metrics\statistics.py src\mavs_ch11b\metrics\contribution.py scripts\build_ablation_metrics.py scripts\build_component_contribution_scores.py scripts\build_specialist_failure_slices.py scripts\build_high_corruption_slices.py`
  - Result: passed.
- `py -m pytest`
  - Result after Phase 3 implementation: `30 passed in 22.84s`.
  - The suite includes all prior Phase 1 and Phase 2 tests plus the seven Phase 3 tests required by `WorkPlan.md`.

Benchmark evidence:

- Metric row counts:
  - `results/metrics/locked_clean/metric_rows.csv`: `3600` rows.
  - `results/metrics/audit_clean/metric_rows.csv`: `3600` rows.
  - `results/metrics/locked_corruption/metric_rows.csv`: `28800` rows.
  - `results/metrics/audit_corruption/metric_rows.csv`: `28800` rows.
  - Total metric rows: `64800`.
- Confidence interval row counts:
  - locked clean: `6048`.
  - audit clean: `6048`.
  - locked corruption: `48384`.
  - audit corruption: `48384`.
- Seed-level variance row counts:
  - locked clean: `6048`.
  - audit clean: `6048`.
  - locked corruption: `48384`.
  - audit corruption: `48384`.
- Contribution outputs:
  - component contribution rows: `48600`.
  - audit confirmation delta rows: `4860`.
  - specialist-failure slice rows: `5400`.
  - high-corruption slice rows: `16200`.
- Coverage stress audit:
  - locked clean: `180` paired groups, each with `20` system/ablation rows.
  - audit clean: `180` paired groups, each with `20` system/ablation rows.
  - locked corruption: `1440` paired groups, each with `20` system/ablation rows.
  - audit corruption: `1440` paired groups, each with `20` system/ablation rows.
  - All `48600` contribution rows were formula-checked against their referenced full and ablated metric rows.
  - All contribution rows had `paired_row_identity_verified = True`.
  - All specialist-failure rows had `corruption_family = specialist_failure`.
  - All high-corruption rows had `corruption_level >= 0.6`.
- Deterministic rerun evidence for contribution and slice scripts:
  - `component_contribution_scores.csv`: before and after `ededa0981609d567afa69a922121cf0a510faf4ca6e016e0362d21d711f422ff`.
  - `audit_confirmation_deltas.csv`: before and after `033adabfe00ecc5053fa870bd57270d66b91c9c8797415089ac797772fb027ab`.
  - `specialist_failure_slices.csv`: before and after `a0cf09532bed25b4e459040e637e9e3a6cd2568f9b8a0c162f159b9abf6fcdf4`.
  - `high_corruption_slices.csv`: before and after `a6f86eeab6d27caf1a5a9b6e54457de00083460a3bbc4bb0a7229f4a5db9e1e5`.

Artifact hashes:

| Artifact | SHA-256 |
| --- | --- |
| `results/metrics/locked_clean/metric_rows.csv` | `7a974f614bbe5e48f48ddbfd5ddbf63f93861be35d37836b49f40a0a06d8da4c` |
| `results/metrics/locked_clean/confidence_intervals.csv` | `2653ac696a01e387951ebd85ee5fe3dfb4947d562d55befa7d9651c71eee3038` |
| `results/metrics/locked_clean/seed_level_variance.csv` | `ed58ee57fdcf325500fc643f875b8ef21a119d6cdf477f16f0adeff2090806ce` |
| `results/metrics/locked_clean/metric_manifest.json` | `8a18c60d1455ec732123440a9914b65b3b44c75e52eb5cfe331de8da8d778d6d` |
| `results/metrics/audit_clean/metric_rows.csv` | `d4166392a8085bde9354ef3e038b20501204a9a3bc9b690d160606de4af4c5e9` |
| `results/metrics/audit_clean/confidence_intervals.csv` | `6fcad35638b5f36a7b6ebdef8d09801eb79367322a8b2e6dc01c1d7cf5dfc758` |
| `results/metrics/audit_clean/seed_level_variance.csv` | `c660e8d014da23e9b3baec78a40b3f0527cb2b0ba8b5ab6792384c1886e21329` |
| `results/metrics/audit_clean/metric_manifest.json` | `d712f7c4f92a5e306bdd375a92d42fccdc6247d065d457019d47073f53ff3769` |
| `results/metrics/locked_corruption/metric_rows.csv` | `7f6270618bc67da0fbd16e58f16957e156bbb9dec27abe590dedcfb343263ad4` |
| `results/metrics/locked_corruption/confidence_intervals.csv` | `06c19ba512d4a14522cdbbf1de13e3e51e507fe31196392654c953b271877f03` |
| `results/metrics/locked_corruption/seed_level_variance.csv` | `baa20e3f7f1bfd05af025afa8f3704e7c9e98d59e373febd251bad6fcee45827` |
| `results/metrics/locked_corruption/metric_manifest.json` | `a772c8292ad438150dce6e4dd25e16be9dc24062a2bb590ada32a5d4d3dbde3c` |
| `results/metrics/audit_corruption/metric_rows.csv` | `1472304e165bd938b3886f69b133d18a3a938180d337b4885d6b1b63d2e32b18` |
| `results/metrics/audit_corruption/confidence_intervals.csv` | `94ed9138b418b4dce87a8b211df484d0e8ace2ccadb7a40b7a5636363ce0364d` |
| `results/metrics/audit_corruption/seed_level_variance.csv` | `fd6a8e67da290506706b7b87280be759c15c5ab628baba19ebdc90a51ce8e21b` |
| `results/metrics/audit_corruption/metric_manifest.json` | `a66734f92bfad3b45da5ab473acc2bf120375e4d0859e4c6227f362b5c0477c4` |
| `results/metrics/contribution/component_contribution_scores.csv` | `ededa0981609d567afa69a922121cf0a510faf4ca6e016e0362d21d711f422ff` |
| `results/metrics/contribution/audit_confirmation_deltas.csv` | `033adabfe00ecc5053fa870bd57270d66b91c9c8797415089ac797772fb027ab` |
| `results/metrics/contribution/component_contribution_manifest.json` | `4ac1f7e5f4742d375748da51445fda86bef40592f62f9358cbd3c3493882c9e7` |
| `results/metrics/contribution/specialist_failure_slices.csv` | `a0cf09532bed25b4e459040e637e9e3a6cd2568f9b8a0c162f159b9abf6fcdf4` |
| `results/metrics/contribution/specialist_failure_manifest.json` | `24ea0f8c93febd99a1b1be4eb50f712d9d67568e64f74e20a724fc74e182b90d` |
| `results/metrics/contribution/high_corruption_slices.csv` | `a6f86eeab6d27caf1a5a9b6e54457de00083460a3bbc4bb0a7229f4a5db9e1e5` |
| `results/metrics/contribution/high_corruption_manifest.json` | `f5992fadffa6e832d3358dd73ce92589b2a37ba312588b7fa67b949b3251600c` |

Console log inventory:

| Log ID | Comment line | `console.log` line | Comment text |
| --- | --- | --- | --- |
| `PHASE3-LOG-001` | `scripts/build_ablation_metrics.py:198` | `scripts/build_ablation_metrics.py:199` | `Initialize Phase 3 metric definition execution.` |
| `PHASE3-LOG-002` | `scripts/build_ablation_metrics.py:200` | `scripts/build_ablation_metrics.py:201` | `Record immutable classification, calibration, robustness, stability, and statistics definitions.` |
| `PHASE3-LOG-003` | `scripts/build_ablation_metrics.py:207` | `scripts/build_ablation_metrics.py:208` | `Finish Phase 3 metric aggregation after all matrix artifacts are written.` |
| `PHASE3-LOG-004` | `src/mavs_ch11b/metrics/governance.py:68` | `src/mavs_ch11b/metrics/governance.py:69` | `Load frozen Chapter 10A static ensemble weights for static-rebalancer ablations.` |
| `PHASE3-LOG-005` | `scripts/build_ablation_metrics.py:215` | `scripts/build_ablation_metrics.py:216` | `Load one frozen Phase 2 matrix for metric aggregation.` |
| `PHASE3-LOG-006` | `scripts/build_ablation_metrics.py:219` | `scripts/build_ablation_metrics.py:220` | `Compute control-system metrics from frozen final prediction outputs.` |
| `PHASE3-LOG-007` | `scripts/build_ablation_metrics.py:227` | `scripts/build_ablation_metrics.py:228` | `Reconstruct registered ablation metrics from frozen Pure MAVS-GC traces.` |
| `PHASE3-LOG-008` | `scripts/build_ablation_metrics.py:273` | `scripts/build_ablation_metrics.py:274` | `Write one matrix's Phase 3 metrics, confidence intervals, variance rows, and manifest.` |
| `PHASE3-LOG-009` | `scripts/build_component_contribution_scores.py:84` | `scripts/build_component_contribution_scores.py:85` | `Load all Phase 3 metric rows for component contribution scoring.` |
| `PHASE3-LOG-010` | `scripts/build_component_contribution_scores.py:89` | `scripts/build_component_contribution_scores.py:90` | `Compute paired component contribution scores against FULL-000.` |
| `PHASE3-LOG-011` | `scripts/build_component_contribution_scores.py:120` | `scripts/build_component_contribution_scores.py:121` | `Write component contribution and audit confirmation artifacts.` |
| `PHASE3-LOG-012` | `scripts/build_specialist_failure_slices.py:26` | `scripts/build_specialist_failure_slices.py:27` | `Load contribution scores for the mandatory specialist-failure slice.` |
| `PHASE3-LOG-013` | `scripts/build_specialist_failure_slices.py:46` | `scripts/build_specialist_failure_slices.py:47` | `Write the specialist-failure slice table and manifest.` |
| `PHASE3-LOG-014` | `scripts/build_high_corruption_slices.py:27` | `scripts/build_high_corruption_slices.py:28` | `Load contribution scores for the mandatory high-corruption slice.` |
| `PHASE3-LOG-015` | `scripts/build_high_corruption_slices.py:48` | `scripts/build_high_corruption_slices.py:49` | `Write the high-corruption slice table and manifest.` |

Model training status:

- No Chapter 11B model training was performed.
- No upstream model reconstruction was performed.
- No local model checkpoint artifacts were created.
- `test_no_retraining_guard.py` and `test_no_tuning_guard.py` pass after Phase 3.

WorkPlan compliance:

- Complete and compliant.
- Clean and corruption metrics are separated into their own directories.
- Locked and audit metrics are separated into their own directories.
- Metric rows cover the required datasets, splits, systems, ablations, corruption families, corruption levels, seeds, and specialist composition present in Phase 2.
- Every ablated contribution score is paired against `FULL-000` using identical row identity fields.
- Confidence intervals are generated where group sample size is at least two.
- Specialist-failure and high-corruption stress-slice tables are generated.
- Metric definitions were coded before artifact inspection and were not changed after result inspection.
- Deviation: the first full `py scripts\build_ablation_metrics.py` run reached the tool timeout after writing all four matrix outputs. The artifacts were then verified by manifest hashes, full test suite, and a separate stress audit. The heavy metric CSVs are generated locally under `results/metrics/` and intentionally ignored by git; `.gitkeep` files and manifest JSONs are trackable.

## Phase 4 - Figures, Tables, And Reviewer-Facing Evidence

Status: not started.

Planned scope:

- Build deterministic tables and figures.
- Include full versus ablated comparisons, degradation rankings, contribution scores, calibration plots, robustness plots, safety/rejection tradeoffs, stability plots, governance summaries, and trace summaries.

Files expected from WorkPlan:

- Reporting modules under `src/mavs_ch11b/reporting/`.
- Table and figure scripts.
- Required CSV reports.
- Required PNG figures.
- Phase 4 tests.

Implementation evidence:

- Pending.

Tests:

- Pending.

Benchmark evidence:

- Derived from Phase 3 only.

Model training status:

- Must remain none.

WorkPlan compliance:

- Pending.

## Phase 5 - Reports And Claim-Support Ledger

Status: not started.

Planned scope:

- Build the Chapter 11B ablation report and supporting calibration, robustness, safety, explainability, and governance reports.
- Build claim-support ledgers in CSV and JSON.
- Ensure every claim references generated artifacts.

Files expected from WorkPlan:

- Report config.
- Claim ledger and report builder modules.
- Report scripts.
- Markdown reports.
- Claim-support ledgers.
- Phase 5 tests.

Implementation evidence:

- Pending.

Tests:

- Pending.

Benchmark evidence:

- Derived from Phase 3 and Phase 4 artifacts only.

Model training status:

- Must remain none.

WorkPlan compliance:

- Pending.

## Phase 6 - Verification, Reproduction, And Release Readiness

Status: not started.

Planned scope:

- Hash every artifact.
- Verify registry integrity, experiment completeness, deterministic reruns, no hidden tuning, no retraining, claim support, locked/audit separation, and `Path.md` completeness.
- Provide `reproduce_all.py`.

Files expected from WorkPlan:

- Verification modules.
- `scripts/hash_artifacts.py`
- `scripts/verify_artifacts.py`
- `scripts/reproduce_all.py`
- `results/verification/artifact_inventory.json`
- `results/verification/verification_report.md`
- `results/verification/release_manifest.json`
- Phase 6 tests.

Implementation evidence:

- Pending.

Tests:

- Pending.

Benchmark evidence:

- Final verification of all prior phases.

Model training status:

- Must remain none.

WorkPlan compliance:

- Pending.

## Running Implementation Ledger Requirements

For every future implementation step, this file must record:

- The WorkPlan phase followed.
- Files created or changed.
- Code produced.
- How the code maps to the WorkPlan.
- Commands run.
- Test outputs.
- Benchmark outputs.
- Model training status.
- Artifact paths and hashes.
- Row counts and matrix completeness counts.
- Deviations from `WorkPlan.md`.
- Whether the implementation follows the WorkPlan.
- Whether claims are supported by locked evidence, audit evidence, both, or neither.

No later phase should be marked complete until this ledger contains enough detail for a reviewer to reproduce what was done and verify whether it followed `WorkPlan.md`.
