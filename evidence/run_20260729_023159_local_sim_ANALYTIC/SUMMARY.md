# Evidence Package — local_sim

**Run:** `run_20260729_023159_local_sim`  
**Generated:** 2026-07-29 03:39:32 UTC

---

## Figures

- `10_value_weighted_kta.png` — Value-weighted vs standard kernel-target alignment: training curves and the AUPRC / economic-recall ablation.
- `01_error_concentration.png` — H1, measured on VALIDATION at the operating threshold: share of volume vs share of errors inside the routing band, and band placement on the score distribution.
- `02_pr_roc_curves.png` — Precision-recall and ROC, full held-out test set, baseline vs cascade.
- `03_operational_impact.png` — False-positive alert and alert-volume reduction at fixed fraud recall — source of the proposal target ranges.
- `04_kernel_structure.png` — Gram matrix, eigenvalue spectrum (PSD correction), and off-diagonal spread — the concentration diagnostic.
- `05_controls.png` — Quantum kernel against both controls. Quantum must exceed the cascade control AND the classical RBF for the contribution to be real.
- `06_sensitivity_and_shap.png` — Observable-level local sensitivity (quantum branch) alongside classical SHAP. The quantum panel is a derivative, not an additive decomposition.

## Data

- `operational_metrics.csv` — Operational metrics at constant recall.
- `kernel_train_psd.npy` — shape [500, 500]
- `controls_comparison.csv` — Band-level AUPRC across controls.
- `quantum_attribution.csv` — Attribution over projected observables.
- `classical_attribution.csv` — SHAP attribution over classical features.
- `phi_train.npy` — shape [500, 30]
- `phi_test.npy` — shape [250, 30]
- `predictions_full_population.csv` — Fraud probability, binary prediction and routing flag for every transaction.
- `metrics_mandated.csv` — Challenge-mandated metrics, full held-out test set.

## Provenance

- `environment.json`
- `config.json`
- `qaoa_feature_selection.json`
- `gpu_ising_comparator.json`
- `value_weighted_kta.json`
- `device_local_sim.json`
- `sample_declaration.json`

## Headline results

| Metric | XGBoost baseline | Quantum cascade |
|---|---|---|
| AUC-ROC | 0.8972 | 0.8973 |
| AUPRC | 0.5160 | 0.5161 |
| F1 | 0.3584 | 0.3600 |


## Quantum execution declaration

Stratified sampling, fraud ratio preserved. Train 500, test 250, total 1000 samples. 3 circuits per sample, 2048 shots. Dataset: IEEE-CIS

## Run log

```
[02:31:59] run started — backend=local_sim
[02:32:00] json -> environment.json
[02:32:00] json -> config.json
[02:35:35] json -> qaoa_feature_selection.json
[02:36:00] json -> gpu_ising_comparator.json
[03:34:46] json -> value_weighted_kta.json
[03:34:46] figure -> 10_value_weighted_kta.png
[03:38:38] figure -> 01_error_concentration.png
[03:38:38] figure -> 02_pr_roc_curves.png
[03:38:38] figure -> 03_operational_impact.png
[03:38:38] table -> operational_metrics.csv (4 rows)
[03:38:39] figure -> 04_kernel_structure.png
[03:38:39] array -> kernel_train_psd.npy (500, 500)
[03:38:39] figure -> 05_controls.png
[03:38:39] table -> controls_comparison.csv (4 rows)
[03:38:39] figure -> 06_sensitivity_and_shap.png
[03:38:39] table -> quantum_attribution.csv (30 rows)
[03:38:39] table -> classical_attribution.csv (429 rows)
[03:39:31] json -> device_local_sim.json
[03:39:31] array -> phi_train.npy (500, 30)
[03:39:31] array -> phi_test.npy (250, 30)
[03:39:32] table -> predictions_full_population.csv (88581 rows)
[03:39:32] table -> metrics_mandated.csv (2 rows)
[03:39:32] json -> sample_declaration.json
```
