# Trident Quantum — GQAIC 2026 Phase 1 Evidence Repository

Supporting evidence for the Phase 1 concept proposal **"When Does Quantum Become Deployable for Fraud Detection? A Governance-Grade Evaluation Framework and Confidence-Band Cascade for Card-Not-Present Fraud"**, submitted to the 2026 Global Quantum + AI Challenge, HSBC track (Quantum-Enhanced Credit Card Fraud Detection for Digital Payment Ecosystems).

**Entrant:** Judith Ann Sarjeant · Team Trident Quantum · Individual entrant, independent personal research capacity. No employer data, systems or proprietary information is used or referenced.

This repository exists so that every quantitative claim in the proposal can be traced to an executed source. It contains run evidence, results files, the executed notebooks, and a consolidation script — not the proposal documents themselves.

## Repository layout

```
notebooks/
  GQAIC2026_HSBC_ProjectedKernelCascade_july_pilot.ipynb   July pilot (executed outputs)
  GQAIC2026_HSBC_ProjectedKernelCascade_august_run2.ipynb  August run2 (executed outputs)
evidence/
  run_20260729_023159_local_sim_ANALYTIC/   July run evidence folder (as written by the run)
  run2_20260802_155829_CONSOLIDATED/        August run2 evidence (post-hoc consolidation, see below)
results/
  july/     July run results (metrics, manifest, phi arrays, predictions, sensitivity)
  august/   August run2 results (summary, phi arrays, hardware & cross-platform files, figures)
scripts/
  persist_run2_evidence.py                  Script that generated the consolidated folder
```

## Claim → evidence map

| Proposal claim | Evidence |
|---|---|
| Classical baseline: val AUPRC 0.5443 · test AUPRC 0.5160 · AUC-ROC 0.8972 · 88,581 test txns (temporal holdout) | `results/july/metrics_local_sim.csv`; notebooks (baseline cells, identical in both runs) |
| Operating threshold 0.5113 · band [0.4457, 0.5970] · ~5% of validation volume | `results/august/run2_summary.json` |
| H1 error concentration: 36.4% FPs · 7.3× · 14.7% FNs · band prevalence 7.43% val / 7.01% test | `results/august/run2_summary.json` |
| H2 band AUPRC: quantum 0.1262 · RBF 0.1102 · re-ranking 0.0868 · original classical 0.1075 | `results/august/run2_summary.json`; `evidence/run2_.../data/stats_band_inference.json` |
| Bootstrap 95% CIs and permutation p-values (0.372 / 0.121 / 0.482); verdict: directional, statistically unresolved — Hold | `evidence/run2_20260802_155829_CONSOLIDATED/data/stats_band_inference.json` |
| Feature-selection ablation 0.1915 / 0.1256 / 0.1179 / 0.0741 · 429-feature comparator 0.1193 · SHAP-overlap 1/1/10/0 | `evidence/run2_.../data/selection_ablation.json`; `results/august/run2_summary.json` |
| Execution declaration: 2,000/1,000/1,000 samples · 102/74/70 fraud · 12,000 circuits · 2,048 shots · 10 qubits · 39 observables | `results/august/run2_summary.json`; phi arrays (2000×39, 1000×39) |
| Gram statistics: γ = 29.83 · off-diag mean 0.426 / sd 0.453 · clipped negative eigenvalue mass 7.2×10⁻¹¹ | `results/august/run2_summary.json`; recomputable from `results/august/phi_train_run2.npy` |
| Cross-platform agreement 0.9987 (Aer, SV1) · 50/50 samples on ibm_kingston / ibm_fez · depth 39/40 · 18 two-qubit gates | `results/august/hardware_cross_platform.csv`, `heron_hardware.json`, `hardware_all.json` |
| Hardware noise effect: off-diagonal spread 0.222 → 0.171 (−23%) | `results/august/hardware_all.json` |
| July H2: kernel 0.0931, trailing RBF by 0.008; no operational gain (0 decision changes at 60/80/90% recall; +0.73% FP alerts at 70%) | `evidence/run_20260729_.../data/controls_comparison.csv`, `operational_metrics.csv` |
| Cost-scenario ρ sweep (44.10 / 14.70 / 4.41) and value-weighted KTA H3 result (value capture 0.640 → 0.831; AUPRC 0.121 → 0.094) | `evidence/run2_.../data/cost_scenario_sweep.json`; July notebook cell 46 |

## Provenance notes (read before auditing)

- **The July evidence folder is exactly as the run wrote it**, including its known imperfections: `provenance/config.json` was snapshotted mid-run and records `N_BAND_TRAIN: 250`, while the manifest and the actual arrays reflect the final value of 500. It is left uncorrected deliberately.
- **`run2_20260802_155829_CONSOLIDATED` is a post-hoc consolidation, not an original run log.** The August run's Figure B1 statistics, ablation overlap counts and the July ρ sweep originally existed only as executed-notebook output. `scripts/persist_run2_evidence.py` transcribed them into JSON, with the source notebook and cell recorded per file in `provenance/consolidation.json` and SHA-256 hashes in `provenance/index_sha256.json`. No computation was re-run.
- **`results/august/hardware_cross_platform.csv` contains a self-comparison placeholder** on the `ibm_heron` row (`phi_corr = 1.0`, `phi_rmse = 0.0`). These fields are blanked, with explanation, in the corrected copy inside the consolidated evidence folder. Simulator agreement values (0.9987) are measured and unchanged.
- Notebook filename mapping: the consolidation provenance references the notebooks under their working filenames (`GQAIC2026_HSBC_ProjectedKernelCascade_test.ipynb`, `SUN_notebook_run2_CLEAN.ipynb`); they are published here under the descriptive names in `notebooks/`.

## Data access

The IEEE-CIS Fraud Detection dataset is **not redistributed here** (Kaggle competition license). Obtain it from https://www.kaggle.com/c/ieee-fraud-detection and place `train_transaction.csv` / `train_identity.csv` where the notebooks expect them. All preprocessing, the temporal split, feature engineering and band calibration are performed inside the notebooks.

## Reproducibility

Runs were executed on qBraid (Jupyter, `/home/jovyan`) with IBM Quantum (ibm_kingston, ibm_fez — Heron r2) and Amazon Braket (SV1, DM1, local simulators). Seeds, configuration hashes, package environment and device properties for the July run are in `evidence/run_20260729_.../provenance/`. The August run's configuration is embedded in `results/august/run2_summary.json` and the executed August notebook. Hardware job identifiers are retained in the evidence and hardware JSON files.

## AI-assistance disclosure

AI-assisted engineering (code generation, experiment orchestration, statistical tests, documentation and review) was used under the entrant's supervision. All methodological decisions, quantum executions, validation and submitted results are the entrant's responsibility.

## License

Code (notebooks and scripts): MIT — see `LICENSE`. Evidence and results files are provided for verification of the associated submission; please cite the submission if you build on them.
