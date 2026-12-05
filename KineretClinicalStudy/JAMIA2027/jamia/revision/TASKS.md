# Revision tasks

The [analysis handoff](ANALYSIS_HANDOFF.md) records the latest status by reviewer comment and links to received results. The [revision plan](REVISION_PLAN.md) contains the analytical specifications. Record verified changes and manuscript locations in the [response letter](RESPONSE_TO_REVIEWERS.md).

| ID | Task | Depends on | Deliverable | Status |
|---|---|---|---|---|
| T1 | Reproduce submitted results on the VM and reconcile denominators | Available now | Versioned baseline, mortality reconciliation, cohort flow counts, 14-row sampling frame | Open |
| T2 | Arrange independent chart review and validate the scores | Arrange now; sample from T1 | Adjudicated per-rule agreement table with uncertainty and error analysis | Open |
| T3 | Audit drug mappings, meal timing, nutrition, weight, and outcome definitions; build guideline crosswalk | Source dictionaries and clinical input | Reviewed mappings, source crosswalk, and sensitivity results | Open |
| T4 | Rebuild exposure windows and applicability-aware scores | T1 baseline; incorporate T3 corrections | Verified 24-, 48-, and 72-hour cohorts with a record of score and group changes | Open |
| T5 | Refit outcome models and quantify absolute risks | T3–T4 | Reconciled estimates, balance tables, subgroup and sensitivity results | Open |
| T6 | Analyze hospital trends and investigate a comparison group | Check rollout dates now; use T1 and corrected scores for estimates | Six hospital trends, segmented estimates, and decision on permissible attribution | Open |
| T7 | Inventory MIMIC-IV portability and scope a pilot | Inventory can begin now; pilot follows core analyses | Rule coverage, mapping effort, and evidence for the portability claim | Open |
| T8 | Revise manuscript and finalize the point-by-point letter | Verified outputs from preceding tasks; supervisor’s example for letter style | Clean and marked manuscripts, supplement, figures, and response with verified locations | Open |

## First VM session

**R1.1 supervisor decision pending.** Design-stage case review was joint, iterative, and unblinded after grading, without separate reference scores. Discuss whether a new stratified audit is feasible. T2 describes the requested audit.

**R1.2 meal sensitivity completed.** The [meal timing notebook](../../../../../Mediator/analysis/revision/Reviewer_1_Comment_02_meal_timing_sensitivity.ipynb) scored 250 sampled admissions. The five-scenario results from the supplied output are recorded in Supplementary Appendix S6 and Answer 1.2.

**R1.2 weight sensitivity completed.** The [basal weight notebook](../../../../../Mediator/analysis/revision/Reviewer_1_Comment_02_basal_weight_sensitivity.ipynb) scored 500 admissions. Five used the fallback for an administered dose. See Supplementary Appendix S7 and Answer 1.2. Nutrition support and insulin-source reporting remain open.

**R1.4 descriptive analysis completed.** The [pattern applicability notebook](../../../../../Mediator/analysis/revision/Reviewer_1_Comment_04_pattern_applicability.ipynb) covered 48,352 admissions. Whole-stay and closed-window applicability results are recorded in Appendix S8 and Answer 1.4. Fresh full-cohort runs also save a VM-only score cache.

**R1.4 outcome analysis complete on the VM.** The [early-HYPER IPTW notebook](../../../../../Mediator/analysis/revision/Reviewer_1_Comment_04_early_HYPER_stratified_IPTW.ipynb) analyzed 48,142 admissions, including 9,670 without and 38,472 with a Mediator HYPER event in the first 48 hours. Across glycemic analyses, early HYPER was recorded in 10,647/17,326 above-median admissions and 27,825/30,816 at-or-below-median admissions. The adjusted pooled glycemic models had a maximum absolute standardized mean difference of 0.123. Within the strata it was 0.076 without early HYPER and 0.025 with early HYPER.

| Outcome | Pooled baseline OR | Pooled OR with early HYPER adjustment | No early HYPER OR | Early HYPER OR |
|---|---:|---:|---:|---:|
| Hyperglycemia | 0.761 | 1.290 | 2.805 | 1.342 |
| Severe hyperglycemia | 0.790 | 1.261 | 2.173 | 1.351 |
| Hypoglycemia | 1.469 | 1.777 | 2.497 | 1.764 |
| Severe hypoglycemia | 1.454 | 1.737 | 1.942 | 1.746 |
| Linked mortality | 0.858 | 0.990 | 1.156 | 0.952 |

**R1.4 written up for supervisor review.** The marked abstract, Methods, Results, Discussion, Conclusion, Appendix S8 and Answer 1.4 distinguish the fixed 48-hour findings from the submitted comparisons. The revised interpretation is that early hyperglycemia materially changed the associations and the effect of implementation on complications remains uncertain.

**Combined revision run completed on the VM.** The [revised causality notebook](../../../../../Mediator/analysis/revision/causality_analysis_revision.ipynb) produced `revision_e1va3c4s`. The [48-hour outcomes report](results/revision_e1va3c4s_outcomes.txt) now records weighted absolute risks, paired monitoring, documented-diabetes and continuous-score results, detailed balance for hyperglycemia and mortality, and diagnostics for the shared early-HYPER propensity fit that did not converge. Incorporate these outputs in the manuscript and response. Component estimates, hospital slopes, cohort profiles, and the updated figures are still awaiting their VM reports.

**Inputs outside the combined run.** Chart agreement needs independent chart review. Causal inference about implementation needs a credible comparison series or documented rollout variation. Mapping fidelity, the portability pilot, and source-level clinical provenance require their own documentation or data.

**R1.10 and R2.1 wording and level estimate drafted.** Each hospital's prepublication trajectory is the reference. The pooled immediate change was −0.31 percentage points (95% CI −1.50 to 0.89). Review the slope and breakpoint sensitivities, then incorporate the updated Figure 1.

- [ ] Identify the exact analysis revision, input extract, knowledge base, and cached tables used for submission.
- [ ] Reproduce Table 1 and Supplementary Table S2 death counts and Figure 2 denominators. Record the first filter or join at which populations diverge.
- [ ] Generate eligible counts for all 14 recommendation rows by hospital and period so the chart-review sample can be drawn.
- [ ] Record the run identifier and aggregate output locations below.

**R1.6 primary comparison.** Refit the Table 3 overall-score models for all four glycemic outcomes with admission, routine and steroid-related glucose monitoring omitted. Use the same verified cohort, exposure window, aggregation, covariate set and model procedure for the paired analysis with and without monitoring. Recompute the median split and weights for the revised exposure. Report loss of score coverage and compare on the common scored population.

**R1.6 archive replay.** The direct Firth likelihood fit for ordinary hyperglycemia converged and recovered the published OR of 0.175 (95% CI 0.154–0.200). With monitoring removed, only 3 of 10,510 admissions scored above the median and all 3 had the outcome. The propensity fit converged, but there was no finite OR and maximum absolute standardized mean difference was 1.746. The three other original ORs also reproduced. Their archived sensitivity ORs were 0.202 (0.182–0.224) for severe hyperglycemia, 1.230 (1.114–1.357) for hypoglycemia, and 1.233 (1.096–1.386) for severe hypoglycemia.

**R1.6 standalone notebook.** The [monitoring exclusion notebook](../../../../../Mediator/analysis/revision/Reviewer_1_Comment_06_glucose_monitoring_exclusion.ipynb) reads the archived Table 3 design matrix. If the original propensity iteration fails, the notebook fits the same Firth objective directly.

**R1.9 counts, flow diagram and pooled mortality refits recorded.** The [mortality audit notebook](../../../../../Mediator/analysis/revision/Reviewer_1_Comment_09_mortality_reconciliation.ipynb) reproduced the person-level and admission-level rates and the archived Table S2 counts. See Table 1, Figure 2 legend, and Supplementary Figure S1 in Appendix S9. The primary 48-hour mortality ORs using linked death dates were 0.996 (95% CI 0.918–1.081) under the original attribution rule and 0.977 (0.899–1.063) with one admission per death. The 24- and 72-hour comparisons are in Appendix S8.

## Completion log

**VM report format.** Paste the [print cell](../../../../../Mediator/analysis/revision/print_causality_revision_results.py) into a new notebook cell to read completed run `revision_e1va3c4s`. Start with `REPORT = 'outcomes'`. Use `publication`, `components`, `cohort`, or `figures` for the other results. Share the printed text in sections.

**R1.4 analysis choice.** The two-group overall-score analysis replaces the first-HYPER daily analysis in the revision package. The daily analysis remains available in its own notebook.

| Date | Task | Verified result and output reference | Manuscript or response location |
|---|---|---|---|
