# Dynamic-IV algebra and exclusion-restriction sensitivity: independent calculations

**Status: mathematical identity and hypothetical scenarios only.** These materials add reproducible calculations to the source-based methodological commentary without coupling the GitHub repository to a PDF/manuscript version.

## Exact source and correction

Landais et al. (2026), *Gender Without Children*, Section 5.3, equations (8)–(10), defines a relative difference `D(j,k) = [m(j,k)-m(j,0)]/m(j,0)` but its printed Eq. (8) also contains an extra `+1` on the right. With the published normalization of relative differences the identity consistent with Eq. (9) is `D(j,k) = P(j-k) + rho(k)`; equivalently the *ratio* `m(j,k)/m(j,0) = 1+P(j-k)+rho(k)`. **This is a printed inconsistency, not proof of an estimation-code error.**

If a fixed set of fertility-timing groups `K` has nonnegative weights `q(k)` summing to one, and their age-invariant differences `rho(k)` satisfy `sum_K q(k)*rho(k)=0`, then at any event time `e`, if all `j=e+k` are observed and the nonparent counterfactual is identified,

```
  sum_K q(k)*D(e+k,k) = P(e) + sum_K q(k)*rho(k) = P(e).
```

When outcomes are only observed for a subset `A(e)`, let `Q(e)=sum_A q(k)` and `w(k,e)=q(k)/Q(e)`. Then renormalized aggregation becomes `P(e) + sum_A w(k,e)*rho(k)`; unnormalized aggregation becomes `Q(e)*P(e) + sum_A q(k)*rho(k)`. The zero-mean condition for the *full* `K` does not enforce zero for `A(e)`. Group-specific age trends would add a further term. Because the paper defines an additional nonparent group (`k=infinity`), it would also help to state whether `q(k)` is normalized conditional on finite first birth.

### Hypothetical support check

`run_iv_sensitivity.py` assumes two equally weighted first-birth ages 25 and 35 with relative heterogeneity +0.10 and -0.10. True event-time effect is set to zero. Outcomes exist for ages 20–42. At e=-5, both groups contribute, bias is zero; at e=+10, only age-at-first-birth 25 remains, giving an *illustrative* +0.10 term if weights are renormalized. This **is not a finding about the original researchers' actual weighting, sample restrictions, or estimates**.

### Exclusion-restriction sensitivity

Let `DeltaY` be the reduced form for an earnings outcome, `pi` be the first stage for a consistently defined parenthood treatment, and `d` be a hypothetical net earnings effect of all nonparenthood MRKH pathways, all on the same measurement and adjustment scale. Under a simplified additive model with the remaining IV assumptions maintained:

```
  beta(d) = (DeltaY-d)/pi
  beta(d)/beta(0) = 1-d/DeltaY    [DeltaY != 0].
```

The five *assumed* direct-path shares `d/DeltaY = -0.25,-0.10,0,+0.10,+0.25` produce relative-IV multipliers `1.25,1.10,1.00,0.90,0.75`. We do not assume or estimate a Swedish first stage or clinical direct-effect size, and these are **not confidence intervals, effect bounds, causal corrected estimates, or a clinical calibration**. Age-varying direct paths, adoption definition, treatment-effect heterogeneity, selection, and counterfactual construction could complicate the scalar model.

## Run and inspect

```bash
python run_iv_sensitivity.py
python verify.py
```

Outputs: `outputs/iv_sensitivity_scalefree.csv` and `outputs/event_time_support_toy.csv`. Scripts require no confidential data or external Python package. The working paper and its cosmetic revisions remain separate from this research package.
