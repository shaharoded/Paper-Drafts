# JAMIA major revision work plan

**Manuscript** amiajnl-2026-021137 · **Decision** November 17, 2026 · **Revision due** December 17, 2026

**Working objective.** Establish how accurately Mediator measures each inpatient diabetes care process across six hospitals. Describe changes around guideline publication and estimate associations with later complications. The strength of the claims will depend on chart agreement, the available comparison design, and the corrected analyses.

**Start with Step 1 on the Kineret VM.** VM access is available. Arrange the chart review in Step 2 at the same time, since clinical reviewer availability determines the schedule. The checkboxes track completed work. Record the date, code revision, output location, and any decision that affects interpretation when closing a step.

Use the [task tracker](TASKS.md) to record progress and the [response letter](RESPONSE_TO_REVIEWERS.md) to record verified changes and their locations.

## 1. Reproduce the submission and establish the denominators

**Target November 23–25 · AE, R1.4, 6, 9, 13, 19**

- [ ] Freeze the manuscript, knowledge base, ETL mappings, notebook, input extract identifiers, and environment used on the VM. Preserve the original outputs in a separate run directory. The notebook inspected locally matches the copy in the paper’s retained code archive. Verify which version and cached inputs produced the submitted numbers.
- [ ] Reproduce Tables 1–4, Table S2, and the plotted populations of Figures 1–3. For each, record the unit, date field, filters, join losses, eligible admissions, people, events, and score formula. Log discrepancies before replacing any estimate.
- [ ] Export a 14-row table with eligible admissions, scored admissions, and contributing opportunities by hospital and period. Distinguish a recommendation, a pattern, and a scored aspect where one pattern supplies multiple rows. Use these counts to draw the validation sample.
- [ ] Build an admission-level ledger linking person, encounter, hospital, admission/discharge dates, inclusion route, period, score availability, first outcome time, and linked death date. Use it to generate the STROBE/RECORD flow diagram and all later denominators.
- [ ] Complete the R1.9 mortality audit and cohort flow below.
- [ ] Enumerate people in pre only, post only, both, and neither comparison period. The published period counts leave 10,567 admissions outside the two periods if the cohort definitions align. Verify where these admissions fall and use person IDs to calculate overlap.

**Completion check:** Every published number used as a baseline has a reproducible source or a documented discrepancy. A clinician can draw the chart sample from the denominator table.

### R1.9 mortality audit

**Reviewer request.** Reconcile Table 1's 9.58% with the 3,130, 3,130, and 2,793 positive admissions in Table S2 and the rates shown in Figure 2. Check whether one death was attributed to several admissions under the −14/+30-day discharge window. Add a STROBE/RECORD cohort flow diagram.

- [ ] Reproduce the published denominators and numerators in one read-only notebook. For Table 1, compute both the person-level rate and the admission-level rate using the saved cohort and `visits_master.csv`. The ETL's cohort summary counts each person once. Verify whether this is the source of 9.58%. For Table S2, count positive admissions and eligible admissions in the saved 24-, 48-, and 72-hour matrices and trace changes back to the visit and Mediator records. The ETL places the DEATH marker at the recorded end of the visit when the linked mortality flag is present. Use the actual linked death timestamp to audit timing. For Figure 2, reproduce the original scored-admission join and date and duration filters. Count admissions and deaths before and after the plotted-bin exclusions.
- [ ] Quantify attribution using the linked death timestamp and person ID. Count people who died, admissions flagged, deaths flagged for multiple admissions, and flagged admissions starting after the recorded death. Audit conflicting or missing identifiers or dates. Read the saved visit master, the Mediator database, and the model CSVs. Keep visit-level data on the VM and share aggregate tables.
- [ ] Compare with a proposed one-admission attribution rule. Give priority to an eligible admission containing the recorded death. Otherwise, use the most recent eligible discharge within 30 days before death. Report unresolved ties or timestamps separately. Compare the death counts and rates on the same cohort before and after applying the rule. Review the results before deciding which mortality estimates need refitting, including the R1.4 mortality row.
- [ ] Use the actual ETL eligibility and linkage flags to count admissions and people at each cohort step, then show the analysis-specific denominators for Figure 2 and Table S2. Use these counts for the STROBE/RECORD flow diagram and the point-by-point response.

## 2. Validate each recommendation against source charts

**Start November 23–25, target adjudication by December 10 · AE, R1.1, 2, 3, 13, 17**

- [ ] Identify authorized chart abstractors and an adjudicator. Document their independence from guideline authorship and rule development. Verify access to source medication administration, reconciliation, diet, feeding, and nursing records where available.
- [ ] Before viewing results, write the abstraction form and sampling protocol. Cover all six hospitals, both periods, low/middle/high scores, and engine-assigned inapplicable cases. Enrich rare rules and disputed insulin/medication cases. Set precision targets per rule using eligible counts, anticipated agreement, and workload. Record selection probabilities.
- [ ] Blind abstractors to engine outputs. For each opportunity capture applicability, action or withholding, timing, contraindications, chart-derived score, and indeterminate status. Double-read a prespecified subset, adjudicate disagreements, and keep human–human agreement separate from chart–engine agreement.
- [ ] Report per-rule denominators and intervals. For binary decisions give confusion counts, sensitivity, specificity, and agreement. For graded scores give paired differences, mean absolute error, and an absolute-agreement measure. Account for repeated opportunities per admission and enrichment when giving population estimates. Describe failure modes and rules with insufficient precision.

**Completion check:** Each recommendation has an agreement result or an explicit limitation with its denominator. If the audit cannot be completed by the deadline, prioritize an early editorial extension decision.

## 3. Verify clinical mappings and score assumptions

**Target November 26–December 3 for mapping checks, December 10 for sensitivities · R1.2, 3, 12–14, 17, 18**

- [ ] Trace basal, bolus, and IV insulin records to source workflow, event timestamp, route, dose, and administered/held/cancelled status. Confirm what the ETL category `given_in_hospital` means at each site. The authors confirmed that a clinician records chronic medications at admission.
- [x] Clarify the intentionally grouped withholding rule in the manuscript, QATP description, and response to R1.3. Full credit denotes no recorded inpatient administration among documented home users. The interpretation assumes complete administration capture and can reflect formulary practice.
- [ ] For insulin after hyperglycemia, document synthetic meal times, the binary overlap rule, insulin types, and handling of fasting, enteral feeding, and parenteral nutrition. Inventory nutrition fields and completeness by site. Prespecify narrower/wider meal windows around the original ±2 hours, clock shifts, and analyses restricted to documented intake or excluding documented fasting when available. Report eligible counts, mean score, and fraction scoring zero. Replace the manuscript’s hypothetical insulin trapezoid with a verified graded rule.
- [ ] For weight-based dosing, quantify use of the 81-kg fallback by site and period. Repeat using measured pre-dose weights only and alternative fallback values anchored to the observed distribution. Report changes in denominators and scores.
- [ ] Crosswalk all 14 rows to the Hebrew source page/section, English rendering, population, trigger, action, exceptions, timing, threshold, XML identifier, and grading rule. Identify author operationalizations. Add direct, partial, or absent counterparts in period-appropriate ADA and Endocrine Society guidance. Rescore comparable parameter changes where clinically defensible and document exceptions.
- [ ] Separate coded ketoacidosis from the derived acidosis/IV-insulin proxy. Count overlap, inspect ketone availability, and run ketone-supported or coded-only sensitivities as feasible. Obtain the troponin analyte, assay, units, and site/time changes for the threshold of 600. Revise unsupported endpoint labels and use “hyperosmolality” consistently.

**Completion check:** A clinician can trace each published score and disputed outcome to its clinical source, computable definition, and supporting data. Quantify the effect of mapping changes separately from model changes.

## 4. Rebuild the landmark cohorts and adherence exposures

**Target November 26–December 3 · R1.4, 6, 8, 9**

- [ ] Use 48 hours as the proposed primary landmark and 24/72 hours as sensitivities. Require continued observation and outcome-specific at-risk status at the landmark. Establish eligibility using only diagnoses documented by then or qualifying glucose events already observed. Repeat in the documented-diabetes subgroup. Report losses by entry route.
- [ ] Give cases and controls the same exposure window ending at the landmark. The archived notebook can aggregate until the qualifying event for cases or discharge for controls. Check timestamps for all contributing inputs, including the response that completes a rule anchored before the landmark. Define handling of unresolved opportunities. Rebuild first-48-hour covariates used at 24 hours or omit them.
- [ ] Construct composite exposures from applicable, evaluable clinical scores before feature imputation. The archived notebook median-imputes QA aspects and selects all double-underscore columns for IPTW, which can fold missingness indicators into the score. Keep eligibility, missing source information, and scored failures distinct. Use eligible admissions for component-level analyses. Verify aggregation over aspects, days, and patterns against the published specification.
- [ ] Report the distribution of applicable pattern counts per admission and the component mix by early glycemia, site, and score stratum. Document excess-missing feature removal, imputation, and indicators in the original Firth models and the handling chosen for the revised models.
- [ ] Prespecify incident versus recurrent glycemic outcomes and their follow-up horizons. A patient with the endpoint before the landmark is ineligible for a first-event analysis of that endpoint. Use a separate recurrence analysis if studying that group.
- [ ] Independently trace sample admissions from raw timestamps to the final model rows. Include an opportunity spanning the landmark, an inapplicable rule, a patient discharged before 72 hours, and a case qualifying only after the cutoff.

**Completion check:** Every exposure is fixed by its landmark, and missing flags never contribute numeric adherence. Tabulate original versus corrected eligible counts, scores, and median-group assignments.

## 5. Rerun outcome models and report clinical magnitudes

**Target December 4–10 · R1.4–8, 11, 15, 16; R2.2–3**

- [ ] Refit component Firth and overall/component IPTW analyses. Present a reconciliation for headline estimates, including the reported hyperglycemia OR of 0.175, from original reproduction through fixed windows, corrected scoring, corrected eligibility, and final adjustment. Retain direction changes and null results.
- [ ] Prespecify presenting glucose and early glycemic severity strata, including an unmeasured group. Report adjusted and stratified results, component eligibility, and testing intensity. State when early severity may already reflect treatment.
- [ ] Rerun all four glycemic models after removing admission, routine, and steroid-related glucose monitoring from the composite. The archived exclusion list removes routine monitoring in both Firth and IPTW. Publish each revised component list, undefined scores, follow-up time, and testing intensity.
- [ ] Export the actual propensity covariates retained per model, their source, timing, missingness, and exclusions. Examine severity, indications, and contraindications measurable before exposure. Publish balance before/after weighting, overlap, weight clipping, effective sample size, and group/event counts. Address residual confounding and consider an E-value on a suitable risk-ratio scale or a clinically justified negative control.
- [ ] Correct the claim that propensity methods require dichotomization. Fit a flexible continuous-score model and report standardized absolute risks over supported scores. If using generalized propensity scores, diagnose balance and overlap across exposure levels. Retain the median split as a comparison with the submission.
- [ ] Report risks per 1,000 admissions and risk differences with patient-clustered uncertainty. Compare the hypoglycemia correlation and ORs using aligned exposure definitions, populations, windows, and outcomes. Remove the cross-outcome log-odds benefit/harm comparison.
- [ ] Report unadjusted and adjusted mortality ORs per 0.1 points on the same sample. Show counts and intervals by score bin and a flexible curve. Replace the sparse-bin “11% to roughly 3%” claim. Identify whole-stay mortality associations as descriptive.

**Completion check:** Each retained outcome claim has a defined population, time window, estimand, uncertainty interval, and table row. Report estimates with inadequate overlap or sparse events as such.

## 6. Reassess change around publication

**Investigate rollout records November 23–25, target analysis by December 10 · AE, R1.10, 19, 21; R2.1**

The current revision uses each hospital's prepublication trajectory as the historical reference and September 2023 formal publication as the breakpoint. Several recommended practices were already recorded before publication. Interpret departures in level or slope as temporal associations, with other changes around publication as possible explanations.

- [ ] Obtain documented hospital rollout dates, order-set changes, training dates, and contemporaneous workflow or EHR changes. Check availability for the entire August 2022–December 2025 interval, including the year omitted from the original comparison.
- [ ] Plot monthly adherence and denominators for all six hospitals by actual admission date. Verify September 2023 publication and distinguish it from local adoption. Fit segmented models assessing baseline slope, level change, and slope change. Address serial correlation, repeated admissions, case mix, changes in site coverage, and precision of hospital-specific estimates.
- [ ] If rollout dates vary credibly, assess a comparison using later-adopting sites, checking pretrends, anticipation, and spillover. Alternatively, evaluate a clinically defensible concurrent Kineret comparison series with similar measurement and no expected response to the guideline.
- [ ] If neither comparison is credible, present the uncontrolled ITS, state the limitation directly in the response to the editor, and frame the objective and conclusions as temporal associations. If the middle period cannot be recovered, explain what the gap permits estimating.

**Completion check:** Readers can see the pretrend, six site trajectories, and exactly what attribution the design supports.

## 7. Test portability with the INTERVENE MIMIC-IV pipeline

**Inventory by December 3; pilot conditional on core revision progress · R1.12**

The processed MIMIC-IV v3.1 inputs share the event/context structure used in INTERVENE. Use them to test which rules run in a second environment. Patient-specific date shifts and source years preclude using these data as a concurrent control for the September 2023 Israeli publication.

- [ ] Inventory all 14 rows against available MIMIC inputs, units, timestamps, setting, home-medication capture, administrations, and nutrition. Classify each as executable unchanged, executable after mapping, or unsupported. Charted oral intake and scheduled Kineret meals have different meanings.
- [ ] Prespecify a small runnable set. Admission glucose and creatinine are initial candidates. Extend the adapter where necessary, preserve rule versions, and report eligible counts, score distributions, and traced discrepancies. Add a medication rule only when provenance supports it.
- [ ] Record analyst time, clinician time, mappings reused or created, code changes, and unresolved dependencies. For original Kineret curation, distinguish logged effort from retrospective estimates. If the pilot cannot be completed, report the inventory and curation effort and narrow portability claims to demonstrated settings.

**Completion check:** The supplement states exactly what transferred, what changed, what was evaluated, and how much work it took.

## 8. Revise the paper and prepare the response package

**Target December 11–14 for drafting, December 15–17 for verification · AE, R1.9–19, 21–22; R2.1–3**

- [ ] Lead with measurement validity and the value of identifying observable care-process gaps. Discuss the clinical novelty in relation to glucometrics, the CMS severe hypo-/hyperglycemia eCQMs, and basal–bolus trial evidence including RABBIT 2. Reassess the abstract and title against the corrected results.
- [ ] Stratify Table 1 by period and hospital, with insulin exposure, diabetes type including unknown, department mix, missingness, and patient overlap. Add eligible denominators to Table 2 and the cohort flow diagram to the paper or supplement.
- [ ] Regenerate figures from final analytic tables. Display `P<.001` where appropriate, align Figure 1 to August 2022, annotate publication, and provide hospital trajectories and figure-specific denominators.
- [ ] Write a point-by-point reply using the editor’s original numbering, which skips R1.20. For every item give the action, result, and precise paper/supplement location. Disclose verified corrections to the submitted analysis and their effect on interpretation.
- [ ] Verify every abstract value, table, legend, and response against the frozen final outputs. Prepare a clean main document, marked manuscript with visible changes, revised supplement, figures, editable tables, and response letter. Verify author names and file designations before submission.

**Completion check:** All editor and reviewer items are accounted for, deliverables agree numerically, and the corresponding author has reviewed the clean and marked packages.

## Reference files and primary sources

- [JAMIA methods](../methods.tex), [results](../results.tex), [supplement](../supplementary.tex), and [submission/build notes](../README.md)
- [Mediator analysis notebook](../../../../../Mediator/analysis/causality_analysis.ipynb), [insulin rule](../../../../../Mediator/core/knowledge-base/local-patterns/INSULIN_ON_HYPERGLYCEMIA.xml), and [meal context](../../../../../Mediator/core/knowledge-base/contexts/MEAL.xml)
- [Kineret ETL](../../../../../kineret-etl-repo/README.md), [home SGLT2 mapping](../../../../../kineret-etl-repo/index/explorations/drug_exposure/SGLT2_HOME_BITZUA.txt), and [exported concept index](../supplementary-data/concept_index.csv)
- [INTERVENE MIMIC ETL](../../../../../mimic-dataset/README.md), [concept support](../../../../../mimic-dataset/output/support_report.csv), and [MIMIC-IV v3.1 documentation](https://physionet.org/content/mimiciv/3.1/)
- [Israeli position paper](https://ima-contentfiles.s3.amazonaws.com/diabetesAppendixPositionPaper.pdf), [ADA 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC9810470/), [Endocrine Society 2022](https://www.endocrine.org/-/media/endocrine/files/cpg/6_10_22_final_dgac278.pdf), and [hyperglycemic crises consensus report](https://doi.org/10.2337/dci24-0032)
- [Glucometrics](https://pubmed.ncbi.nlm.nih.gov/17037970/), [CMS severe hypoglycemia](https://ecqi.healthit.gov/sites/default/files/ecqm/measures/CMS816v3.html), [CMS severe hyperglycemia](https://ecqi.healthit.gov/now-available-updated-2025-cms871v4-hospital-harm-%E2%80%93-severe-hyperglycemia-hospital-inpatient-electronic-clinical-quality-measure-flow), and [RABBIT 2](https://pubmed.ncbi.nlm.nih.gov/17513708/)
- [Hirano and Imbens](https://onlinelibrary.wiley.com/doi/10.1002/0470090456.ch7) and [Fong, Hazlett, and Imai](https://chadhazlett.com/assets/papers/fong_hazlett_imai_2018_cbps_continuous.pdf) on continuous exposures
