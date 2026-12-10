# Claim-to-file guide

Figures C1–C5 and Tables C1–C3 refer to the commentary's scientific exhibit concepts, not a fixed manuscript layout or document version. The numbering can vary in a later PDF without changing the calculations below.

| Manuscript exhibit or calculation | Primary inputs | Generated checks | Limitations |
|---|---|---|---|
| Table C1 (conclusions) | Manuscript text | N/A | Interpretive synthesis |
| Table C2, Figure C1 (diagnostic PPVs) | `data/validation_counts.csv` | `outputs/validation_ppvs.csv`, `figures/Figure_C1_danish_code_ppv.png` | Danish—not Swedish—code validity |
| Table C3 (ICD families) | `data/table_c3_code_families.csv` | Manual source interpretation | Not a patient-level code audit |
| Figure C2 (selection sensitivity) | `data/published_effects.csv`, `data/figure9_approximate.csv` | `outputs/sample_selection_scenarios.csv` | Hypothetical, not adjusted regression or a bound |
| Figure C3 (specifications) | `data/figure9_approximate.csv` | `figures/Figure_C3_figure9_visual_readings.png` | Bar heights are visual estimates; exact CIs not tabulated |
| Figure C4 (gender-gap shares) | `data/published_effects.csv` | `outputs/aggregate_checks.json` | Ratio point estimates, no CIs |
| Figure C5 (STEM contrast) | `data/published_effects.csv` | `outputs/aggregate_checks.json` | Separate marginal 95% CIs, not tested contrast |
| Dynamic-IV algebra, support counterexample, direct-path sensitivities | Landais et al. (2026), Equations (8)–(10); explicit hypothetical groups and parameters | `run_iv_sensitivity.py`, `outputs/event_time_support_toy.csv`, `outputs/iv_sensitivity_scalefree.csv`; see `DYNAMIC_IV_AUDIT.md` | No Swedish microdata or IV implementation; no bias bounds or corrected estimates |
| Survey earnings, education share, prevalence denominators | `data/published_effects.csv` | `outputs/aggregate_checks.json` | Arithmetic of published aggregates only |
