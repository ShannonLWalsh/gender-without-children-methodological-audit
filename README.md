# Reproducibility materials: *Gender Without Children* methodological commentary

**Research code and published-aggregate data only · independent of manuscript version**

This repository provides the calculations and inputs supporting Shannon L. Walsh's methodological commentary on Landais et al. (2026), *Gender Without Children*. It **does not contain the paper (PDF, DOCX, Markdown, HTML), manuscript-building tools, or final typeset figure snapshots**. The paper can undergo cosmetic or editorial revisions without requiring this repository to change.

## Quick start

Requires Python 3.10+ and the libraries listed in `requirements.txt`:

```bash
python -m pip install -r requirements.txt
python run_analysis.py
python run_iv_sensitivity.py
python verify.py
```

Run the commands from the **extracted repository root**. On Windows, `py` can replace `python`. The Python script reads from `data/`, writes numerical results to `outputs/` and produces five analytic plots in `figures/`. Pre-generated results are included so readers can inspect them without first installing Python.

To check the original source files against their accompanying SHA-256 values before making edits:

```bash
sha256sum -c SHA256SUMS.txt
```

`SHA256SUMS.txt` verifies the *source inputs, scripts, and documentation*; it intentionally omits regenerated results and figures, whose byte representations can depend on software versions. On Windows, install a compatible `sha256sum` program to use this optional command; the Python verification script works without it.

## Repository contents

| Path | Purpose |
| --- | --- |
| `data/validation_counts.csv` | Published Danish diagnostic-validation counts and printed values |
| `data/published_effects.csv` | Transcribed published aggregate estimates, SEs, and source pointers |
| `data/figure9_approximate.csv` | Explicitly approximate visual readings, not original regression output |
| `data/table_c3_code_families.csv` | Interpretive description of broad exclusion-code families |
| `run_analysis.py` | Recalculate PPVs, CIs, diagnostic summaries, selection illustrations, and five plots |
| `verify.py` | Confirm selected independent numerical identities, dynamic-IV scenarios, and generated plot presence |
| `run_iv_sensitivity.py` | Reproduce scale-free direct-path sensitivity and toy changing-support example (stdlib only) |
| `DYNAMIC_IV_AUDIT.md` | Algebraic assumptions, scenario definitions, warnings and exact source pointers |
| `outputs/` | Reference outputs from a successful code run |
| `figures/` | Reproducible *analytical* plots (not the PDF's fixed artwork) |
| `CLAIM_TO_SOURCE.md` | Crosswalk from the commentary's analytical exhibits and claims to inputs/outputs |
| `FIGURE_PROVENANCE.md` | Limitations and distinction between regenerated analytics and paper graphics |
| `SCOPE_AND_LICENSING.md` | Scope, source provenance and redistribution limitations |

## Scope and scientific caveats

These materials reproduce selected **arithmetic checks based on published aggregates** and explicitly hypothetical scenarios. They **do not replicate** the authors' Swedish administrative-register regressions, classification of individual cases, bootstrap implementation, or underlying causal estimates. No confidential or person-level data are included.

In particular:

- The Danish either-code PPV (167/292 = 57.2%) and both-code PPV (78/84 = 92.9%) cannot be interpreted as measured Swedish cohort PPVs.
- The 152-case mean-mixture illustration assumes hypothetical excluded cases would earn the control-group average; it is **not** a re-estimated regression or an empirical bias bound.
- Figure 9 bar heights are approximate readings of a published graphic, not tabulated coefficients or SEs.
- The explained shares of the gender gap are ratios of model-derived point estimates, without derived confidence intervals.
- Marginal confidence intervals for STEM estimates do not establish a significant difference between specifications.
- The dynamic-IV group-support example and direct-path sensitivity multipliers are algebraic/hypothetical only. They are neither Swedish parameter estimates nor corrected causal effects.

This package should be cited **separately from the working paper** if the data or code are reused. The paper itself may be hosted on Zenodo, SSRN or elsewhere, and its layout or version may change without affecting these numerical calculations.

## Source publications

- Landais et al. (2026), *Gender Without Children*, complete working paper and appendix: https://econ.lse.ac.uk/staff/clandais/cgi-bin/Articles/GenderWithoutKids_Complete.pdf
- Herlin et al. (2016), MRKH diagnostic validation, *Human Reproduction*, and Supplementary Table SI: https://doi.org/10.1093/humrep/dew220

The cited third-party articles and publisher supplement are **not included or redistributed**.
