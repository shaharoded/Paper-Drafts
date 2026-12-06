# JAMIA revision: where we stand (for discussion)

Due 17 Dec 2026. Every reviewer comment now has a drafted answer; 19 of 24 are fully closed.

## The bottom line

The revision holds up, but the paper's claim gets smaller. We can no longer say higher adherence goes with fewer complications. What we can say: measuring adherence per recommendation, automatically, is feasible, and it's necessary, because composite scores give misleading outcome links.

## What changed in the results

- **The headline hyperglycemia OR (0.175) was an artifact.** Reviewer 1 was right: patients with early hyperglycemia are scored on harder patterns. Among those patients, the overall score shows no link to later hyperglycemia (OR 0.98).
- **Insulin after hyperglycemia goes with *more* later hyperglycemia** (OR 2.04). Insulin is given when glucose stays high, so this reflects why insulin was given, not harm.
- **The composite score flips sign:** less hyperglycemia with admission and steroid monitoring included (OR 0.74), more without them (OR 1.49).
- **One favorable, logical link:** after a first hypoglycemia, full adherence to the hypo-response steps goes with 4.4 fewer low-glucose days per 100 monitored days. It's a small group (2,234 admissions).
- **Mortality:** OR 0.84 among patients with early hyperglycemia, but a negative-control outcome (cardiovascular events) moves the same way, so this may be residual confounding.
- **Around publication:** the overall score rose no more than unrelated lab tests did (potassium, hemoglobin, albumin). Only glucose monitoring rose beyond them (+6.6 points on admission).

## Cohort definition and the before/after comparison (R1.4)

**The mix of admissions shifted in opposite directions.** From the before to the after period, the visit-master diabetes flag fell from **53.8% to 16.5%** and the share with a Mediator diabetes diagnosis record fell from **84.2% to 51.2%**. Both measures fell at all six hospitals. Glucose-only entry rose from **46.2% to 83.5%**, and the share scored for insulin after hyperglycemia rose from **73.9% to 92.9%**. The ETL audit found no additional diabetes diagnosis codes in its screen. These figures describe the sampled admissions. [Table 14 cohort composition](results/r1_04_cohort_composition_vm.txt) · [Recommendation denominators](results/r1_04_event_anchored_vm_refit.txt#L884)

**This could change how we interpret the overall adherence trend.** R1.4 points out that hyperglycemia triggers recommendations that are harder to meet. If those recommendations apply to more admissions in the after period, the overall score could understate improvement within comparable groups. If we redefine cohort eligibility or report only separate analyses, we could lose sight of how the change in who was scored affects the full-cohort findings. Admissions can meet both the diagnosis and glucose entry criteria. [Reviewer 1, comment 4](JAMIA_DECISION_LETTER.txt#L60)

**The changing mix appears to have masked part of the before/after adherence gain.** Recorded early hyperglycemia rose from **68.9% to 90.1%**. Whole-admission adherence rose **2.05 percentage points** as observed and **6.02 points** with hospital, diabetes flag and glucose-entry mix held at before-period levels. Holding recorded early HYPER fixed as well gave **6.04 points**. All before-period admissions were represented in the period comparison, and adding early HYPER changed the estimate very little. [Fixed-mix period results](results/r1_04_cohort_composition_vm.txt#L166)

**The September 2023 step tells a different story.** On the same strata, the estimated immediate change was **+1.84 points** observed and **+1.62 points** after holding the mix fixed, including early HYPER. This monthly comparison covered **72.7%** of before-period admissions. In the initial Table 15, all three standardized comparisons with unrelated lab processes had confidence intervals that included zero. [Fixed-mix time series](results/r1_04_cohort_composition_vm.txt#L184) · [Initial Table 15](results/r1_04_cohort_composition_vm.txt#L99)

**Should we keep the original cohort as the shared reference?** Showing the pooled change alongside the standardized period comparison and within-group analyses would let readers see how much the overall finding depends on the mix of admissions.

## Decisions needed from you

1. **Chart validation (R1.1).** The editor named it one of the two must-fix items. Today we only say the protocol was reviewed. A small audit, even 100 to 200 admissions spread across hospitals and score ranges, would greatly improve our chances. Can we do one before 17 Dec?
2. **New vs restated recommendations (R2.1).** Which of the 14 recommendations were new or changed in 2023? Any local rollout (order sets, training, dates by hospital)?
3. **Guideline interpretation column (R1.17).** The reviewer notes that several of us wrote the guideline. Rather than map rules to Hebrew passages, Table S1 gets a column saying what the guideline asks and what we chose where it leaves room (windows, frequencies, thresholds). Please check the draft in `revision/R1_17_GUIDELINE_COLUMN.md`.
4. **ADA and Endocrine Society crosswalk (R1.12).** Draft in `revision/R1_12_INTERNATIONAL_CROSSWALK.md`. The glycemic thresholds match ADA. Please check the rows marked [verify], and tell us whether the Israeli 0.2–0.6 units/kg range refers to the basal or the total daily insulin dose.

## Data issues to explain before resubmitting

- **Insulin types look uneven across hospitals** (one hospital shows no basal insulin, two almost no bolus). **Shahar is checking** the insulin code lists the same way before we say anything about it.
- **Over the word limit:** the main text is over 4,000 words. Moving the submitted regression sections to the supplement would cover it.

## Files

- Response letter: `revision/RESPONSE_TO_REVIEWERS.md`
- Marked manuscript: compile `revision/marked.tex` and `revision/marked_supplementary.tex` (changes in red, tagged by comment)
- Original submission: `revision/original_submission/`
