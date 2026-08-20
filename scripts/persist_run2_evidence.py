# ============================================================
#  POST-HOC EVIDENCE CONSOLIDATION — run2_20260802_155829
#  Paste into a notebook cell on qBraid (or run: python persist_run2_evidence.py)
#  from the directory that contains ./results and ./evidence.
#
#  Writes evidence/run2_20260802_155829_CONSOLIDATED/ containing every
#  statistic cited in the proposal that previously existed only as
#  executed-notebook stdout. All values are TRANSCRIBED from executed
#  cell outputs and labelled as such — this is a consolidation record,
#  not a re-execution, and the provenance field says so explicitly.
# ============================================================
import json, csv, hashlib, datetime
from pathlib import Path

RUN = "run2_20260802_155829"
OUT = Path("evidence") / f"{RUN}_CONSOLIDATED"
(OUT / "data").mkdir(parents=True, exist_ok=True)
(OUT / "provenance").mkdir(parents=True, exist_ok=True)

STAMP = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
PROV = {
    "run": RUN,
    "type": "post-hoc consolidation",
    "created_utc": STAMP,
    "statement": (
        "Values transcribed verbatim from executed notebook outputs; no "
        "computation re-run. This folder closes the gap between notebook "
        "stdout and persisted evidence for statistics cited in the "
        "Phase 1 concept proposal."
    ),
    "sources": {
        "august_inference": "notebook_run2__3_.ipynb cell 24 / SUN_notebook_run2_CLEAN__1_.ipynb cell 28",
        "august_selection_ablation": "notebook_run2__3_.ipynb cell 19 / SUN_notebook_run2_CLEAN__1_.ipynb cell 18",
        "july_cost_scenario_sweep": "GQAIC2026_HSBC_ProjectedKernelCascade_test.ipynb cell 46 (run_20260729_023159_local_sim)",
        "hardware_csv_correction": "results/hardware_cross_platform.csv (ibm_heron phi_corr/phi_rmse were self-comparison placeholders)",
    },
    "verified_against_documents": "Trident_Quantum_-_Proposal_August_2026_v2 (+ Appendices), 19 Aug 2026",
}

# ---- 1. August band-level inference (Figure B1 statistics) ----
stats = {
    "run": RUN,
    "scope": "test band, n=1000 (70 fraud), band AUPRC",
    "point_estimates": {
        "Projected quantum": 0.12623234030607808,
        "Classical RBF": 0.11024187636536201,
        "Cascade control": 0.08675625614093735,
        "Original classical": 0.10752687895621353,
    },
    "bootstrap_95CI": {
        "Projected quantum": [0.0869, 0.1911],
        "Classical RBF": [0.0804, 0.1601],
        "Cascade control": [0.0588, 0.1440],
        "Original classical": [0.0770, 0.1691],
    },
    "permutation_vs_quantum": {
        "Classical RBF": {"delta_AUPRC": 0.0160, "p": 0.372},
        "Cascade control": {"delta_AUPRC": 0.0395, "p": 0.121},
        "Original classical": {"delta_AUPRC": 0.0187, "p": 0.482},
    },
    "n_bootstrap": 1000,
    "n_permutation": 1000,
    "verdict": "H2 directionally supported, statistically unresolved (Hold under §4.2 rule)",
}
(OUT / "data" / "stats_band_inference.json").write_text(json.dumps(stats, indent=2))

# ---- 2. August selection ablation, with the overlap column ----
ablation = {
    "run": RUN,
    "scoring": "validation-band AUPRC, matched RBF proxy, 10-feature subspaces; test never opened",
    "table": [
        {"method": "D_wrapper (adopted)", "val_band_AUPRC": 0.1915, "overlap_top10_shap": 1},
        {"method": "A_global_MI",         "val_band_AUPRC": 0.1256, "overlap_top10_shap": 1},
        {"method": "C_shap_band",         "val_band_AUPRC": 0.1179, "overlap_top10_shap": 10},
        {"method": "B_band_MI",           "val_band_AUPRC": 0.0741, "overlap_top10_shap": 0},
    ],
    "ceiling_all_429_features": 0.1193,
    "adopted_features": ["C13","V73","addr2","C2","V40","V147","V220","id_21","V117","D4"],
}
(OUT / "data" / "selection_ablation.json").write_text(json.dumps(ablation, indent=2))

# ---- 3. July cost-scenario sweep + H3 (previously stdout-only) ----
sweep = {
    "source_run": "run_20260729_023159_local_sim (July pilot)",
    "evaluated_on": "validation band",
    "rho_definition": "rho = 4.41 / delta; delta = false-decline cost fraction",
    "sweep": [
        {"scenario": "low_friction",  "delta": 0.10, "rho": 44.10, "val_AUPRC": 0.0811, "fraud_value_capture_at70": 0.5192},
        {"scenario": "base",          "delta": 0.30, "rho": 14.70, "val_AUPRC": 0.0943, "fraud_value_capture_at70": 0.8308},
        {"scenario": "high_friction", "delta": 1.00, "rho":  4.41, "val_AUPRC": 0.1048, "fraud_value_capture_at70": 0.8361},
    ],
    "H3_validation": {
        "standard_KTA":   {"fraud_value_capture_at70": 0.6402, "val_AUPRC": 0.1211},
        "value_weighted": {"fraud_value_capture_at70": 0.8308, "val_AUPRC": 0.0943},
        "reading": "value capture +29.8% at fixed 70% count recall; AUPRC 0.1211 -> 0.0943",
    },
    "base_scenario_predesignated": True,
    "note": (
        "The ablation block inside value_weighted_kta.json (0.0831/0.1361, "
        "0.8668/0.8830) is the base-scenario TRAINING-subsample comparison, "
        "a different measurement from this validation-band sweep."
    ),
}
(OUT / "data" / "cost_scenario_sweep.json").write_text(json.dumps(sweep, indent=2))

# ---- 4. Corrected cross-platform CSV (blank the Heron placeholders) ----
src = Path("results/hardware_cross_platform.csv")
if src.exists():
    rows = list(csv.DictReader(src.open()))
    for r in rows:
        if r["backend"] == "ibm_heron":
            r["phi_corr"], r["phi_rmse"] = "", ""   # self-comparison placeholder removed
    dst = OUT / "data" / "hardware_cross_platform_corrected.csv"
    with dst.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader(); w.writerows(rows)
    PROV["hardware_csv_note"] = (
        "ibm_heron phi_corr/phi_rmse blanked: original values (1.0/0.0) were a "
        "self-comparison placeholder, not measured agreement against the local "
        "reference. Aer/SV1 agreement values (0.9987) are unchanged."
    )

# ---- 5. Copy run2_summary.json in, hash everything, write index ----
summary_src = Path("results/run2_summary.json")
if summary_src.exists():
    (OUT / "data" / "run2_summary.json").write_text(summary_src.read_text())

index = {"files": {}}
for p in sorted((OUT / "data").glob("*")):
    index["files"][p.name] = hashlib.sha256(p.read_bytes()).hexdigest()[:16]
(OUT / "provenance" / "consolidation.json").write_text(json.dumps(PROV, indent=2))
(OUT / "provenance" / "index_sha256.json").write_text(json.dumps(index, indent=2))

print(f"Wrote {OUT}/")
for p in sorted(OUT.rglob("*")):
    if p.is_file():
        print("  ", p.relative_to(OUT))
