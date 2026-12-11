<!-- Standalone supplement: upload alongside the research code and aggregate inputs, not inside the manuscript. -->

**Companion article:** *Gender Without Children—and the Limits of a Natural Experiment*, a methodological commentary on Landais et al. (2026, 11 June).

**Reproducibility:** The code, published aggregate inputs, and verification outputs are maintained in this repository. This document contains no confidential Swedish microdata and does not reproduce the main article.

# Supplementary Appendix — Source Verification and Reproducibility

Scope. This independently distributed supplement accompanies the methodological commentary and contains published-count checks, exact and illustrative formulas, source-version reconciliation, and an audit boundary. It is not a replication of the Swedish individual-level analyses. The separate repository contains executable scripts and datasets but no manuscript files.

### S1. March–June source crosswalk and corrected findings

| Subject | 2 March source | 11 June source |
| --- | --- | --- |
| Education fields and early occupation | Table 4; Figure 11 | Table 3; Figure 7 |
| Marriage and partner characteristics | Table 3 | Table 4 |
| Gender attitudes | Figure 7 | Figure 8 |
| Unconditional earnings | Figure 8 | Figure 9 |
| Earnings robustness | Figure 9 | Figure 10 |
| Earnings over age | Figure 10 | Figure 11 |
| Child penalties and gender-gap ratios | Figures 12 and 13 | Figures 12 and 13 (substantively similar) |
| Partnership-adjusted child penalties | No directly comparable Table IV.1 | Appendix Table IV.1 |
| Complier characteristics | No directly comparable Table IV.2 | Appendix Table IV.2 |

March Table 4 reported an early-diagnosis STEM estimate of 0.152 (SE 0.030), apparently significant. June Table 3 retains 0.152 but reports SE 0.112 (nonsignificant). March Figure 9B visually placed the family fixed-effects earnings bar near 54%, whereas June Figure 10B places it near the 20–22% controlled estimate. Neither March observation may be presented as an unresolved June defect. A4 is more clearly described in June Section 5 and new partner-adjusted and complier analyses have been included.

### S2. Danish diagnostic validation and denominators

Herlin et al. (2016), Supplementary Table SI, provides the numerators and denominators needed to compute positive predictive values. The either-code group satisfies 170+206−84=292 assessed and 112+133−78=167 confirmed. Therefore the either-code PPV is 167/292=57.19%; the joint-code PPV is 78/84=92.86%. Exact two-sided Clopper–Pearson intervals are approximately 51.3–62.9% and 85.1–97.3%. The printed SI percentages are displaced among the final categories and cannot be substituted for arithmetic from the published counts. The broader five-code screening PPV is 168/304=55.3%. None of these figures proves the Swedish PPV absent a disclosed Swedish case definition.

### S3. Swedish case construction and selection

Section 2.3 and Appendix Table I.1 report 259 initial women and 152 Type I cases, implying 107 excluded. Their displayed percentages, however, remain 62.9% and 37.1% rather than 58.7% and 41.3%; the discrepancy is in the printed count-share combination, not eleven literal missing persons. The reported rate of 1 in 6,319 lies outside the Danish 95% interval, 1 in 4,216–5,887; this does not alone identify an ascertainment mechanism or an undercount. The implied population denominator is 259×6319=1,636,621, which warrants clarification against Swedish female live-birth totals and residency eligibility.

Type I exclusions include codes able to capture acquired ear disease, adult cardiovascular or renal illness, hypertension, urinary infections, kidney stones, dorsopathies and back pain. The rule applies irrespective of timing before or after MRKH diagnosis. Inference about the actual number or earnings of legitimately isolated MRKH cases among excluded women requires Swedish person-level diagnoses. In Figure C2, a hypothetical sample mean assuming added cases earn the comparison mean is P(n)=152 P(0)/(152+n). For n=25 this gives 24.4% from 28.4%, or 18.9% from 22%; for n=50 it gives 21.4% or 16.6%. These scenarios do not reproduce the controlled regressions, confidence intervals or selection bounds.

### S4. Earnings reports, subgroup uncertainty and complier profiles

Figure 9 gives the reported headline +28.40% (SE 5.86 pp, approximate normal 95% CI 16.9–39.9%). Figure 10 visually places no-controls, baseline-controls, health-controls and sibling controls in the neighborhood described in Figure C3; only the 28.40/5.86 pair is tabulated precisely. The unconditional/conditional check computes 0.79×110,558=87,341 SEK versus the reported 91,627 SEK; the 4,286 SEK discrepancy is conditional on common, unadjusted weighting and the same underlying observation universe.

| Appendix Table IV.2 characteristic | MRKH compliers | General population |
| --- | --- | --- |
| Father married | 0.5060 | 0.7366 |
| Father divorced | 0.1660 | 0.1226 |
| Mother married | 0.7412 | 0.7539 |
| University graduate | 0.5436 | 0.5585 |
| Labor income at age 22 (thousand SEK) | 74.7521 | 67.2428 |

These figures are descriptions of Abadie-weighted profiles as printed. No standard errors are supplied, and uncertainty or sensitivity of the weights cannot be reconstructed. Under the simple age-40 comparison of 85% versus 30% living with a child, the 55-percentage-point difference divided by 85% is about 64.7%. This is an illustrative implied share under common treatment definition and monotonicity, *not* the exact first stage for the paper's full IV panel.

### S5. Dynamic-IV algebra and changing event-time support

Let D(j,k)=[E(j,k;Y)−E(j,0;Y)]/E(j,0;Y). With a common dynamic penalty P(j−k) and age-invariant timing heterogeneity γ(k), the consistent printed identity is D(j,k)=P(j−k)+γ(k). The extra “1+” on the right-hand side of Equation (8) is incompatible with its left-hand-side relative difference. If the population weights ω(k) sum to one and ∑ω(k)γ(k)=0, then ∑ω(k)D(e+k,k)=P(e), as in Equation (9). This is a printed inconsistency, not a demonstrated software error.

When only timing groups A(e) are observed at an event horizon, event-specific normalized weights w(k,e) give ∑k∈A(e)w(k,e)D(e+k,k) = P(e) + ∑k∈A(e)w(k,e)γ(k). Full-population cancellation need not hold on the restricted support. Example: two equally weighted groups with γ values +0.10 and −0.10 cancel when both are observed; when the second is absent, the offset becomes +0.10. This is an algebraic possibility, not a measured Swedish bias. Source-code implementation, support weights and first-stage counterfactual uncertainty remain unavailable.

### S6. Exclusion-restriction sensitivity scenarios

With the same reduced-form/first-stage scale and a hypothetical direct non-parenthood path δ, the adjusted simple Wald effect is β(δ)=(ΔY−δ)/π. Relative to β(0), it equals 1−δ/ΔY. For assumed direct-path contributions of −25%, −10%, 0%, +10%, +25% of ΔY, the relative multipliers are 1.25, 1.10, 1.00, 0.90, 0.75. The scenarios identify no plausible empirical interval for δ. Clinical evidence concerning psychological, sexual or anatomical experiences has not quantified a direct annual-earnings effect.

### S7. Other aggregate checks and evidentiary limits

Figure 13 gives gender-gap point estimates that are 30.37% observed and 8.97% counterfactual for ages 20–42, producing (30.37−8.97)/30.37=70.46%. For ages 32–42, 30.57% and 3.67% produce 87.99%. Neither ratio has a published confidence interval. Table 2 controlled university graduation is 0.023 (SE 0.035), 95% interval approximately −4.6 to +9.2 percentage points. Table 3 adjusted STEM is 0.033 (SE 0.092), while early-diagnosis STEM is 0.152 (SE 0.112), normal intervals approximately −14.7 to +21.3 and −6.8 to +37.2 points respectively. Table 4 controlled divorce is about 0.052 (SE 0.025). Appendix Table V.1 reports adjusted survey earnings 10,514.39 SEK (SE 3,271.07) against 14,236 SEK, approximately 73.9% of that control mean; no causal equivalence to the Swedish registry result follows.

Because the original Swedish microdata and estimation scripts are not public here, none of these recalculations independently re-estimates the clinical sample, sibling models, bootstrap intervals, IV first stage or survey regressions. Visual readings, transcribed counts and assumed scenarios are kept distinguishable throughout. Researchers should consult the cited primary source for all actual regression estimates.

### S8. Open research materials

Executable analysis scripts, nonconfidential aggregate inputs, figure-generation scripts, independent arithmetic verification tests and source-change records are maintained in this repository. The repository excludes the main manuscript, manuscript-building files, and Swedish patient data. This supplement is maintained independently so editorial revisions to the manuscript do not require changes to research materials. The scholarly revision supersedes March-specific readings while preserving the source-history audit.
