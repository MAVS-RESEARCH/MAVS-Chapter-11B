# MAVS Chapter 11B Governance Ablation Matrix

This repository implements Phase 1 of the Chapter 11B workplan: foundation import and ablation registry locking.

Chapter 11B is an ablation study over the completed Chapter 10B robustness benchmark. Phase 1 does not train models and does not execute ablation experiments. It validates the frozen Chapter 10B foundation, defines every governance ablation before execution, and writes hash-locked manifests required by later phases.

## Upstream Dependency

Default Chapter 10B local path:

```powershell
C:\Users\Saif malik\MAVS-Ch10B
```

Override with `MAVS_CH10B_ROOT` or edit:

```text
configs/ch10b_import/source.yaml
```

## Phase 1 Commands

Import and verify the Chapter 10B foundation:

```powershell
python scripts/import_ch10b_foundation.py
```

Build and lock the ablation registry:

```powershell
python scripts/build_ablation_registry.py
```

Run the Phase 1 test suite:

```powershell
python -m pytest
```

## Phase 1 Outputs

- `results/ch10b_import/ch10b_import_manifest.json`
- `results/ch10b_import/ch10b_import_report.md`
- `results/ablation_registry/ablation_registry_locked.yaml`
- `results/ablation_registry/ablation_registry_manifest.json`

## No-Training Policy

Chapter 11B imports frozen Chapter 10B artifacts. Phase 1 creates no model checkpoints, performs no fitting, and does not modify Chapter 10B artifacts.

