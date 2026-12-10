#!/usr/bin/env python3
"""Reproduce scale-free exclusion-sensitivity and event-support toy calculations.

All parameter choices in this file are HYPOTHETICAL. This is not a
re-estimation, approximation, or error test of the Swedish restricted data.
Requires Python >=3.10, standard library only.
"""
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

# Hypothetical nonparenthood direct path as share of an unspecified,
# same-scale reduced form DeltaY, with nonzero DeltaY and fixed first stage.
ratios = [-0.25, -0.10, 0.0, 0.10, 0.25]
with (OUT / "iv_sensitivity_scalefree.csv").open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["assumed_direct_fraction_of_reduced_form", "iv_ratio_relative_to_zero_direct", "interpretation"])
    for r in ratios:
        w.writerow([f"{r:.2f}", f"{1-r:.2f}", "hypothetical; not a Swedish estimate or bound"])

# Illustrative two-cohort setup, not empirical birth-timing data.
# Full-support weights sum to one and weighted heterogeneity is zero.
groups = [
    {"first_birth_age": 25, "weight": 0.50, "rho": +0.10},
    {"first_birth_age": 35, "weight": 0.50, "rho": -0.10},
]
assert abs(sum(g["weight"] for g in groups)-1.0)<1e-12
assert abs(sum(g["weight"]*g["rho"] for g in groups))<1e-12
with (OUT / "event_time_support_toy.csv").open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["event_time", "observed_first_birth_ages", "Q_observed_weight", "renormalized_bias_B_e", "unnormalized_rho_sum", "note"])
    for event_time in (-5, 10):
        obs = [g for g in groups if 20 <= g["first_birth_age"]+event_time <= 42]
        Q = sum(g["weight"] for g in obs)
        renorm = sum(g["weight"]*g["rho"] for g in obs)/Q if Q else float("nan")
        raw = sum(g["weight"]*g["rho"] for g in obs)
        w.writerow([event_time,";".join(str(g["first_birth_age"]) for g in obs),
                    f"{Q:.2f}",f"{renorm:.2f}",f"{raw:.2f}","hypothetical, not observed Sweden data"])
print("Saved outputs/iv_sensitivity_scalefree.csv and outputs/event_time_support_toy.csv")
