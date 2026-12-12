# JAMIA revision: where we stand after your comments

Due 17 Dec 2026. Thank you for the comments: all of them are now in the letter and the paper. One point is left to settle together, the validation answer (R1.1), at the end of this note.

**In the attached zip:**

- `1_Response_to_reviewers.pdf`: our draft answers, comment by comment (page and line references get filled in last).
- `2_Revised_manuscript_marked.pdf` and `2_Revised_supplement_marked.pdf`: the revision with every change in red, tagged by the reviewer comment it answers.
- `3_Revised_manuscript_clean.pdf` and `3_Revised_supplement_clean.pdf`: the same revision without markup.
- `4_Original_manuscript.pdf` and `4_Original_supplement.pdf`: the submission the reviewers read.
- `5_R1.17_guideline_column_draft.pdf`: the guideline column, with your corrections (now in Table S1).
- `6_R1.12_ADA_Endocrine_Society_crosswalk_draft.pdf`: the ADA and Endocrine Society crosswalk (now Supplementary Appendix S12).

## The bottom line

The revision holds up, but the paper's claim gets smaller. We can no longer say higher adherence goes with fewer complications. What we can say: measuring adherence per recommendation, automatically, is feasible, and it's necessary, because composite scores give misleading outcome links.

## What changed in the results

- **The original hyperglycemia OR (0.175, with Firth and IPTW agreeing) doesn't hold within entry subgroups.** Both models were fit to the same composite score. Patients with early hyperglycemia are scored on harder recommendations, as Reviewer 1 suggested. Split by early hyperglycemia, the overall score shows no link to later hyperglycemia among patients with it (OR 0.98, 35,057 admissions). In patients without it, the score is mostly glucose monitoring, and more testing finds more hyperglycemia (OR 1.87). The null result doesn't rule out a benefit: sicker patients are both more likely to fall short of the protocol and more likely to stay hyperglycemic, which works against seeing one.
- **Insulin after hyperglycemia goes with *more* later hyperglycemia** (OR 2.04). Insulin is given when glucose stays high, so this most likely reflects why insulin was given rather than harm.
- **The composite's direction depends on what it includes:** less hyperglycemia with admission and steroid monitoring included (OR 0.74), more without them (OR 1.49).
- **One favorable, logical link:** after a first hypoglycemia, full adherence to the hypoglycemia-response steps goes with 4.4 fewer low-glucose days per 100 monitored days. It's a small group (2,234 admissions).
- **Mortality:** OR 0.84 among patients with early hyperglycemia. We report it as an association: its E-value is 1.62, so a moderately strong unmeasured factor could account for it. Cardiovascular events are now simply reported as an outcome (OR 0.575), not as a negative control, since they are a diabetes complication the protocol can affect.
- **Around publication:** the overall score rose no more than unrelated lab tests did (potassium, hemoglobin, albumin), even after accounting for the change in patient mix below. Only glucose monitoring rose beyond them.

## The patient mix changed between the two periods

- **Documented diabetes fell sharply:** from 54% of admissions before publication to 17% after, at all six hospitals. The diagnosis records the Mediator reads fell too (84% to 51%). Admissions entering on glucose criteria alone rose from 46% to 84%.
- **It's not missing codes.** We screened for diagnosis codes that appear only after publication and are absent from our lists, and found none.
- **The change is abrupt.** It happens in August 2023, the same month the number of monthly admissions in our data halves. Our data access was capped at about 30,000 patients selected by the diabetes and hyperglycemia criteria, so the monthly admission counts depend on that sample.
- **What it does to adherence:** the patients after publication had more early hyperglycemia (90% vs 69%), so they were scored on harder recommendations. The overall score rose 2.1 points as observed, and 6.0 points when the after period is reweighted to the before-period mix (hospital, documented diabetes, glucose entry and early hyperglycemia). The immediate change at publication (September 2023) was +0.8 points as observed and +1.6 points with the mix held fixed. Unrelated lab tests rose at least as much at publication (+2 to +3 points), observed or with the mix held fixed, so there's still no rise specific to the guideline beyond glucose monitoring.

## Settled after your comments

1. **Guideline column (R1.17).** Table S1 now states, for each recommendation, what the guideline asks. Your two corrections are in: basal frequency reads as a daily dose (no "1 to 4"), and patients on home basal insulin are explicitly exempt from the weight-based dose.
2. **ADA and Endocrine Society crosswalk (R1.12).** Now Supplementary Appendix S12. Every citation and recommendation number was checked against the source text. With 0.2–0.6 units/kg as a daily basal dose, our upper bound is about twice the ADA basal share. We report this difference rather than rescore under ADA, because we assess adherence to the protocol the clinicians were following.
3. **New vs restated recommendations (R2.1).** Compared with the 2009 national protocol, five recommendations are new in 2023 (steroid glucose monitoring, creatinine on admission, withholding the SGLT2/sulfonylurea group, and stopping high-risk drugs on admission and after hypoglycemia), the basal dose was revised, and eight restate 2009 practice, including glucose monitoring. Training to align all six hospitals began with publication in September 2023, and the following year is excluded as the adoption period. This explains why glucose monitoring, an existing recommendation, rose beyond the controls.
4. **Which before/after number leads.** The observed change (+2.1 points) leads; the case-mix correction (+6.0) is reported in Results.

## One point to discuss: validation (R1.1)

The editor named this one of the two must-fix items. We will not run a new audit: the clinicians who would perform it are the clinicians who built the knowledge base, so a new audit could not be blinded or independent. Our answer is that the scores were validated against patient records during development:

- Each encoded rule was reviewed for fidelity to the position paper.
- Several dozen patients, sampled across the patterns, were reviewed against their full trajectories to check how each pattern scored against the patient's course.
- This follows earlier computational work in Yuval's group built on clinician-specified temporal-abstraction knowledge.
- Table S1 documents every encoding choice, and the engine and knowledge base are openly released, so any rule can be inspected and rerun.

To make this as strong as possible, please send us the concrete details you remember: roughly how many patients were reviewed, who reviewed them, and how many hospitals they came from. Specific numbers will carry much more weight with the editor than "several dozen".
