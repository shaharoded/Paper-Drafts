# Response to the editor and reviewers

**Manuscript ID** amiajnl-2026-021137

**Title** Automated, Component-Level Assessment of a National Inpatient Diabetes Guideline: Adherence and Its Association with Hospitalization Complications Across Six Hospitals

Dear Dr. Bakken, Associate Editor, and Reviewers,

Thank you for reviewing our manuscript. Your comments identified two questions central to its interpretation. How closely do the automated scores agree with the care documented in source charts? And how much can the temporal comparison tell us about changes around guideline publication?

The revision changes the paper's outcome findings. Reviewer 1's reading of the submitted hyperglycemia OR was correct: it reflected which recommendations each admission was scored on. Stratified by early hyperglycemia, the composite score showed no association with later hyperglycemia, and an event-anchored analysis showed that reactive insulin associations follow the indication for treatment. Adherence to the hypoglycemia-response recommendations was associated with fewer subsequent days below 70 and 54 mg/dL. For the temporal comparison, a controlled interrupted time series showed that the overall score did not change at publication more than unrelated laboratory processes did, while glucose monitoring rose beyond them. We revised the abstract, results, discussion and conclusion accordingly.

## Associate Editor

### Editorial priorities — Validation and the pre–post comparator

**Response** For the temporal comparison we added two concurrent references: each hospital's own prepublication trend, and a controlled interrupted time series against care processes the guideline does not address (potassium, hemoglobin and albumin measured in the first 24 hours), recorded in the same hospitals and EHR. The overall score did not change at publication beyond these controls, while the glucose-monitoring recommendations rose in level and slope beyond them. We revised the objective to describe changes around publication rather than effects of publication. See Answers 1.10 and 2.1. For validation, the knowledge base was validated against patient records during development: the clinical authors reviewed the trajectories of several dozen patients, sampled across the patterns, to check how each pattern scored against the patient's course. Table S1 now documents, for each recommendation, what the guideline asks and the encoding choices we made. See Answers 1.1 and 1.17.

**Location in the revision** Abstract, Methods (“Temporal analysis”), Results, Figure 1, Discussion, and Supplementary Appendix S11 [final page and line references].

## Reviewer 1

### R1.1 — Validate the 14 recommendations against stratified chart review

**Comment 1.1** “The adherence scores were not validated against chart review. Please audit a stratified sample of admissions across hospitals and score ranges, and report agreement for each recommendation.”

**Answer 1.1** The knowledge base was validated against patient records during development. The clinical authors reviewed each encoded rule for fidelity to the position paper, then reviewed the trajectories of several dozen patients, sampled across the patterns, to check how each pattern scored against the patient's course. This validation was not blinded: the clinicians who would perform a new audit are the same clinicians who specified the knowledge base, so their ratings would not be independent of the scores. This follows earlier computational work from our group that builds on clinician-specified temporal-abstraction knowledge (Weisman Raymond and Shahar, Stud Health Technol Inform 2023; Weisman Raymond and Shahar, Big Data Cogn Comput 2026). We now describe this validation in Methods.

To let readers judge each rule directly, Table S1 now states what the guideline asks and the encoding choices we made (Answer 1.17), and the engine and full knowledge base are openly released.

**Location in the revision** Methods (“Guideline adherence assessment”) and Supplementary Table S1 [final page and line references].

### R1.2 — Meal timing, fasting, nutrition support, insulin records, and default weight

**Answer 1.2** The insulin rule uses a scheduled meal window to define a scoring opportunity. A window qualifies when it overlaps a high-glucose interval. The rule assigns four hours of modeled coverage after a qualifying insulin record and scores zero if no coverage interval overlaps the eligible window. High glucose outside any such window carries no additional missed-dose penalty. Actual intake and fasting status were unavailable, so a zero can include clinically appropriate withholding.

We rescored the same random sample of 250 admissions under five schedules. The original ±2-hour window yielded a mean score of 0.174 across 210 eligible admissions. Shifting all assumed meals one hour earlier or later gave means of 0.152 and 0.199, respectively. Keeping the original meal times and changing the window to ±1 or ±3 hours gave means of 0.130 and 0.178. The narrower window produced the largest paired change (−0.045 among 209 admissions). Across schedules, 51.4–53.6% of eligible admissions scored zero. The assumed schedule affected the magnitude of the score, while the low mean persisted across the schedules tested.

For the default-weight sensitivity, we replayed the basal dose component in a separate random sample of 500 scored admissions. Of 128 admissions with a weight-normalized dose, five required the 81-kg default (25 of 419 doses). Replacing 81 kg with the observed weight quartiles of 65, 75, and 88 kg changed the overall mean by +0.00097, +0.00042, and −0.00041, respectively. Each alternative changed four admission scores. Among the five admissions that used the default, the corresponding mean scores were 0.749, 0.694, and 0.611, compared with 0.652 at 81 kg. Thus, the sample mean was insensitive to the default, while scores for individual admissions could depend on it. Appendix S7 also reports the measured-weight and pre-dose measured-weight subsets.

Insulin data are administration records, not orders. Inpatient drug records in Kineret are documented administrations (drug types 32818 and 32833), and each carries the administration timestamp used by the rule. NPO status and nutrition support were not modeled because the extract contains no structured record of either. A zero for a meal window can therefore include insulin appropriately withheld from a fasting patient, and we state this in the Limitations.

**Location in the revision** Supplementary Appendix S1 (“Abstraction input”) for administration records; Discussion (“Limitations”) for meal timing, fasting and nutrition support; Supplementary Appendices S6 (meal timing) and S7 (default body weight) [final page and line references].

### R1.3 — Home medications and the SGLT2 discontinuation score

**Answer 1.3** A clinician records chronic medications at admission. We used the corresponding Kineret drug type (32865) to ascertain documented home use and drug types 32818 and 32833 to identify inpatient administrations. We have clarified the scope of the rule previously labeled "SGLT2 discontinuation." The protocol groups SGLT2 inhibitors, repaglinide, glimepiride, glyburide, and glipizide for withholding throughout hospitalization. Among admissions with documented home use of a drug in this group, a score of 1 means that no administration of any drug in the group was recorded during the stay. This interpretation assumes complete recording of inpatient administrations. We agree that formulary practice can produce the same observation. Kineret contains no record of the clinician's decision or reason for withholding a drug, so we cannot distinguish deliberate discontinuation from formulary practice.

**Location in the revision** Supplementary Appendix S1, "Abstraction input". Results and Table 2, "Withholding selected home drugs throughout stay". Supplementary Table S1, corresponding rule description. [Add final page and line references.]

### R1.4 — Applicability, early glycemia, and missing features

**Answer 1.4** Thank you. The revised analyses confirm this reading.

(1) Patterns per admission. At the 48-hour landmark, admissions with early hyperglycemia had a median of four scored patterns (IQR 3–4), and admissions without it had two (2–2). Over the whole stay the medians were six and four. Insulin after hyperglycemia was scored by hour 48 in 97.9% of the first group and in none of the second. Appendix S8 reports the share scored and the mean for every pattern in each group.

(2–3) Adjustment and stratification. All revised models adjust for early glycemic status (mean and peak glucose, number of tests, number of readings of at least 180 and 250 mg/dL, and any hypoglycemia before the cutoff), together with the covariates in Answer 1.5. Among 35,057 admissions with early hyperglycemia, the composite score excluding routine monitoring was not associated with later hyperglycemia (OR 0.983, 95% CI 0.923–1.047), severe hyperglycemia (0.986, 0.932–1.043), hypoglycemia (0.948, 0.843–1.066) or severe hypoglycemia (0.900, 0.780–1.039). Among 7,526 admissions without early hyperglycemia, the scored patterns were mostly glucose monitoring, and higher scores went with more testing (2.98 versus 2.04 tests per monitored day). There the OR was 1.869 (1.649–2.118) with basic adjustment, and no weighting with extended adjustment achieved overlap. The submitted OR of 0.175 therefore reflected the pattern mix, as the reviewer suggested.

Because the insulin recommendations apply whenever hyperglycemia occurs, not only early, we added an event-anchored analysis as the primary analysis for them. Each admission enters at its first hyperglycemic event up to day 12. Adherence is scored through 48 hours after that event, covariates come from before it, and outcomes are counted from the end of that window to day 14 or discharge. We added glucometrics per monitored day (days at or above 180 and 250 mg/dL, days below 70 and 54 mg/dL, and day-mean glucose), which do not depend on length of stay. Among 33,126 admissions, any credit for insulin after hyperglycemia was associated with more subsequent hyperglycemia (OR 2.044, 1.914–2.182; 139.5 more per 1,000), hypoglycemia (1.298, 1.158–1.454) and a day-mean glucose 16.0 mg/dL higher (14.4–17.6), with all pre-event covariates balanced (maximum SMD below 0.001). Correction insulin is given when hyperglycemia persists, and persistent hyperglycemia predicts later hyperglycemia, so we interpret these estimates as confounding by indication within the exposure window. Admissions with credit were also tested more often (3.59 versus 3.19 tests per monitored day). The composite without routine monitoring had the opposite association with hyperglycemia (OR 0.739, 0.699–0.780; day-mean glucose 10.5 mg/dL lower). This reversed when admission and steroid glucose monitoring were also removed (1.486, 1.413–1.563). The direction of a composite therefore depends on which recommendations it contains, which is why the revision reports each recommendation separately.

To separate insulin from its indication, we also compared days of the same admission. Each admission day (24-hour periods from admission, days 1–12) received an insulin score, the mean of the insulin-after-hyperglycemia and routine-basal scores, and was paired with the next day and the day after. Linear models with admission fixed effects adjusted for that day's glucose (mean, peak, share at or above 180 mg/dL, any reading at or below 70 mg/dL), number of tests and day number, with confidence intervals clustered by patient. Each admission is thus compared with itself on days of more and less adherence. Across 113,809 day pairs in 35,096 admissions with early hyperglycemia, full versus no adherence was followed the next day by mean glucose 12.3 mg/dL lower (10.7–14.0), 5.2 percentage points more readings at 70–180 mg/dL (4.2–6.1), and 56.4 fewer hyperglycemia and 76.3 fewer severe hyperglycemia days per 1,000 (Mediator events; 42.4–70.3 and 61.8–90.8). Low readings rose slightly (0.5 points more readings at or below 70 mg/dL, 0.2–0.7; 4.9 more severe hypoglycemia days per 1,000, 0.3–9.5). Two days later the effects were smaller but in the same direction. With the same adjustment, comparing admissions gave the opposite sign (mean glucose 7.3 mg/dL higher, 77.7 more hyperglycemia days per 1,000), which locates the reversal in the comparison between patients. Among 1,397 admissions without early hyperglycemia, mean glucose was 9.4 mg/dL lower (0.9–17.9). The new Figure 4 shows these results, and Supplementary Tables S15 and S16 give them in full.

For the hypoglycemia-response recommendations, anchored at the first hypoglycemic event (2,234 admissions), full adherence was associated with fewer subsequent days below 70 mg/dL (4.4 fewer per 100 monitored days, 0.6–8.2) and below 54 mg/dL (2.6 fewer, 0.1–5.1). The ORs for any recurrent event were 0.820 (0.590–1.140) and, for severe events, 0.704 (0.494–1.002).

(4) Patterns that do not apply. In the submitted Firth models, aspects missing in more than 95% of admissions were dropped. The remaining aspects were median-imputed with missingness indicators, so an indicator could mark only that a recommendation never applied. This explains the “_missing” features in Figure 3. The revised analyses do not impute: each recommendation is analyzed only in admissions where it applied.

We replaced the submitted claim that higher adherence was associated with less hyperglycemia, which rested on a comparison between admissions, with the within-admission result in the Abstract, Results, Discussion and Conclusion.

**Location in the revision** Statistical analysis, Results (“Association with outcomes”), Discussion, Conclusion, and Supplementary Appendices S8 and S11 [final page and line references].

### R1.5 — Propensity covariates, balance, and residual severity differences

**Response** The covariates are now listed in Methods. The core set comprised age, sex, hospital, admission year and the comorbidity score. The extended set, used for all primary estimates, added early glycemic status (mean and peak glucose, number of tests, readings of at least 180 and 250 mg/dL, any hypoglycemia), hours from admission to the anchor event, documented diabetes, documented home basal insulin, home antidiabetic and SGLT2-group drugs, steroids, serum creatinine with a missingness indicator, and inpatient and emergency visits in the previous six months. All were measured before the anchor. We used entropy balancing on means and squares as the primary weighting method and logistic IPTW as a sensitivity analysis. In the primary fit, the largest standardized difference before weighting was 0.540 (peak glucose). After entropy balancing all differences were below 0.001, and after IPTW the largest was 0.029. Effective sample sizes were 8,544 (high adherence) and 18,697 (low). Supplementary Appendix S11 gives the balance table.

Illness severity at presentation is only partly captured. Vital signs, acuity scores and goals of care were not available. We report E-values for every estimate; for insulin after hyperglycemia and later hyperglycemia it was 1.72 (1.67 for the confidence limit). For linked mortality among admissions with early hyperglycemia (OR 0.843), the E-value was 1.62. To test whether this association reflects general care intensity or severity rather than the diabetes protocol, we repeated the mortality model with three care processes the guideline does not address (potassium, hemoglobin and albumin measured within 24 hours of admission). Adding them as covariates left the diabetes OR unchanged (0.843, 0.764–0.931). As exposures, they went in the opposite direction: OR 1.553 (1.391–1.735) for their combined score, and 1.836, 2.954 and 1.592 for each. Among admissions without early hyperglycemia, where the insulin recommendations do not apply, adherence was not associated with mortality (OR 1.038 per 0.1 point, 0.941–1.145). Figure 2 (bottom panel) and Supplementary Table S17 show these results. We present the estimate as an association.

**Location in the revision** Methods (“Statistical analysis”), Supplementary Appendix S11 (balance table), and Discussion (“Limitations”) [final page and line references].

### R1.6 — Monitoring in glycemic outcome models

**Response** We reran the models with monitoring removed. Glucose-monitoring components are now removed from every exposure used for glycemic, hyperosmolality and ketoacidosis outcomes. The primary insulin exposures contain no monitoring component. For the composite, removal changed the result. In the event-anchored cohort, the composite without routine monitoring was associated with less subsequent hyperglycemia (OR 0.739, 0.699–0.780), and removing all monitoring reversed this (1.486, 1.413–1.563, core covariates; no extended weighting achieved overlap). The paired 48-hour analysis on the same 34,530 admissions showed the same reversal (0.752 and 2.337). Composite associations with glycemic outcomes therefore depend on the monitoring components. We no longer interpret them as evidence about care and instead report the recommendation-level estimates.

**Location in the revision** Methods (“Statistical analysis”), Results, and Supplementary Appendix S11 [final page and line references].

### R1.7 — Continuous exposure and dose–response

**Response** We agree, and we have removed the statement. Propensity methods extend to continuous exposures (Hirano and Imbens 2004; Fong, Hazlett and Imai 2018). We retain the binary contrast only for comparison with the submitted analysis. We added a continuous analysis: logistic outcome regression on the same covariates, reported as the OR per 0.1-point increase in adherence. In the event-anchored cohort, the OR for later hyperglycemia per 0.1 point of insulin-after-hyperglycemia adherence was 1.101 (1.086–1.117), and for hypoglycemia 1.034 (1.013–1.056). The direction matched the binary contrasts. In the 48-hour analysis, the composite's standardized risk of hyperglycemia was 607 per 1,000 at the 25th score percentile and 647 at the 75th. In the within-admission analysis (Answer 1.4) we also entered daily insulin adherence in bands. Relative to days scored 0, every band from above 0 to 1 was followed by next-day glucose 9–14 mg/dL lower and 3.8–6.4 percentage points more readings in range, with no further gain at higher bands, while readings at or below 70 mg/dL rose from 0.2 to 0.5 points. The benefit thus appears with any protocol-consistent response.

**Location in the revision** Methods (“Statistical analysis”), Results, and Supplementary Appendix S11 [final page and line references].

### R1.8 — Eligibility based on post-cutoff information

**Response** Eligibility now uses only diagnoses and glucose values recorded before the cutoff (the landmark, or the anchor event in the event-anchored analysis). At 48 hours, 33,251 admissions qualified by documented diabetes and 14,106 by glucose alone; 995 met the original criteria only after the landmark and were excluded. In the diagnosed-diabetes subgroup the event-anchored estimates kept the same direction: OR 1.742 (1.608–1.887) for later hyperglycemia and 1.289 (1.128–1.473) for hypoglycemia with insulin after hyperglycemia.

**Location in the revision** Methods (“Cohort definition”), Supplementary Figure S1, and Supplementary Appendix S11 [final page and line references].

### R1.9 — Mortality counts, repeat attribution, and cohort flow

**Answer 1.9** We reproduced the 9.58% in Table 1 as 2,834 of 29,577 people with at least one death-linked admission. The corresponding admission-level rate was 3,000 of 48,354 (6.20%). Table 1 now gives both numerators and denominators. The submitted Figure 2 used a separately selected population of 48,450 scored admissions with 3,009 death links. The revised Figure 2 is drawn from the Table 1 cohort, as are the reported mortality ORs: 2,992 death-linked admissions among 48,316 (6.19%), after excluding 36 admissions with conflicting linked death timestamps and two with missing covariates. Its displayed bins hold all 2,992 among 48,312 admissions after omitting one bin of four admissions.

We reproduced all three Table S2 mortality counts. The archived 24- and 48-hour models used 50,536 admissions, including 2,182 outside the Table 1 cohort. Both had 3,130 positive admissions. The 72-hour model had 2,793 positive admissions among 50,199. All 337 lost positive admissions had a discharge-stamped death marker between hours 48 and 72. Only eight of these admissions had a linked death timestamp in the same interval. We have clarified this distinction in Methods and Appendix S9.

The original rule linked 156 person and death timestamp pairs to more than one admission, producing 165 additional links. In a sensitivity assigning each death to one admission, the rate changed from 2,992/48,318 (6.19%) to 2,834/48,318 (5.87%). We excluded 36 admissions with conflicting linked death timestamps from both calculations. The single-admission rule prioritized the stay containing the death, followed by the most recent eligible discharge within 30 days.

Supplementary Figure S1 shows the sequential cohort eligibility counts, the
Figure 2 population drawn from the cohort, and the separately constructed
Table S2 populations.

We refit mortality using the linked death timestamp and estimated the one-admission-per-death sensitivity in the same analytic sample. At 48 hours the pooled OR was 0.996 (95% CI 0.918–1.081) under the original attribution rule and 0.977 (0.899–1.063) with one admission per death. The 24- and 72-hour analyses are reported in Appendix S8.

**Location in the revision** Methods, “Cohort definition” and “Outcome definitions,” Table 1, Figure 2 legend, and Supplementary Figure S1 in Appendix S9, “Mortality count and attribution audit.” [Add final page and line references.]

### R1.10 — Pre-existing trend, hospital heterogeneity, and repeat admissions

**Answer 1.10** We included the full monthly series from August 2022 through December 2025, including the months between the original comparison periods. Segmented regression estimated changes in level and slope at publication in September 2023, with Newey–West standard errors for serial correlation; October 2023, the first full month after publication, was a sensitivity breakpoint. Patient-clustered admission-level models replaced the Welch tests.

The pooled level change was −0.31 percentage points (95% CI −1.50 to 0.89) and the slope change +0.12 points per month (0.01 to 0.22). The admission-level model clustered by patient gave −0.32 (−0.88 to 0.24) and +0.15 (0.09 to 0.21). Hospital level changes ranged from −2.94 (Poria, −8.13 to 2.25) to +1.20 (Barzilai, 0.55 to 1.85). Slope changes ranged from −0.09 to +0.56 points per month, and only Gmc's was clearly positive (+0.56, 0.33 to 0.79). Supplementary Appendix S11 gives the segmented estimates, and the controlled comparison is in Answer 2.1.

The case mix changed between periods (Answer 1.19): later admissions more often had early hyperglycemia, which makes the harder insulin recommendations applicable. We therefore reweighted each period to the prepublication distribution of hospital, documented diabetes, glucose entry and early hyperglycemia. The before-to-after change in whole-admission adherence was 2.05 percentage points as observed and 6.04 points with the mix held fixed, so the shift in mix masked part of the gain. At September 2023, the level change on the same strata was +1.62 points (0.68 to 2.55) with the mix held fixed, compared with +1.84 observed. Restricting to admissions entering on glucose criteria gave +1.82 (1.10 to 2.55), and hospital fixed effects +0.15 (−0.84 to 1.13). Supplementary Appendix S11 reports these estimates.

**Location in the revision** Methods (“Temporal analysis”), Results, Figure 1, and Supplementary Appendix S11 [final page and line references].

### R1.11 — Absolute risks and hypoglycemia results

**Response** We removed the comparison of log-odds ratios across outcomes and now report weighted absolute risks and differences per 1,000 admissions, with confidence intervals, for every estimate (Supplementary Appendix S11). For example, in the primary event-anchored analysis, hyperglycemia occurred in 796.6 versus 657.1 per 1,000 with and without credit for insulin after hyperglycemia, and hypoglycemia in 60.6 versus 47.3.

The hypoglycemia findings measure different things. The correlation in the submitted text was between the continuous score and the number of hypoglycemic event days, about 0.05 in the aligned 48-hour sample of 34,365 admissions. The ORs compare any recorded event between weighted high and low adherence groups (1.609, 1.451–1.785). With an event rate near 5%, a weak linear correlation is compatible with a clear difference in the probability of any event. We now report both in the same sample and explain the difference in Results.

**Location in the revision** Results, Discussion, and Supplementary Appendix S11 [final page and line references].

### R1.12 — International recommendations and portability

**Response** (1–2) New Supplementary Appendix S12 (Table S20) maps each recommendation to the ADA Standards of Care 2026, Section 16, and to the Endocrine Society inpatient guidelines (2022, and 2012 where the 2022 update is silent). All 14 recommendations have a counterpart in at least one of them. BMI and creatinine measurement on admission are not stand-alone recommendations in either, but both are inputs these guidelines require for insulin dosing: the starting dose is weight-based, and the Endocrine Society lowers it when GFR is below 60 mL/min. The Israeli guideline makes these measurements explicit.

The glycemic thresholds match ADA: hypoglycemia below 70 and below 54 mg/dL, and insulin initiation at 180 mg/dL or above confirmed twice within 24 hours. Our severe-hyperglycemia outcome threshold (250 mg/dL) has no ADA equivalent. Two parameters differ. The Israeli full-credit daily basal dose, 0.2–0.6 units/kg, reaches about twice the ADA basal share (about 0.15–0.3 units/kg, half of a 0.3–0.6 units/kg total daily dose). ADA also allows SGLT2 inhibitors to continue for heart failure, while our rule credits withholding in all patients. Because the glycemic thresholds coincide, rescoring under ADA parameters would change only the basal dose component. We assess adherence to the Israeli protocol that governed care in these hospitals, so we report this difference rather than rescore against a guideline the clinicians were not following. Supplementary Appendix S7 reports how the basal dose component responds to its main encoding assumption, the default body weight.

(3) We tested whether the same knowledge base could generate scores on the MIMIC-IV v3.1 extract prepared for our separate INTERVenE study (Oded et al., under review). The extract was drawn from ICU-linked admissions and used the same entry criteria as the Kineret cohort: 57,078 adult admissions lasting 48 hours to 14 days with a documented diabetes diagnosis, two glucose measurements of at least 180 mg/dL separated by 2 to 24 hours, or any glucose measurement of at least 250 mg/dL, excluding pregnancy-related admissions.

We retrospectively estimated **1–2 hours of AI-assisted mapping work**. We used AI to identify candidate mappings from the source dictionaries and their coding vocabularies. The adapter linked ICD-9/10 diagnoses, MIMIC-specific laboratory and chart item codes, and recorded medication administrations to Mediator concepts. It also harmonized units and distinguished actual event times from administrative timestamps assigned to billing diagnoses.

After mapping, Mediator generated scores for **10 of the 14 components**. The remaining components require preadmission medication reconciliation. The MIMIC-IV hospital and ICU modules used here lack a dedicated structured record of home medication use. The separate MIMIC-IV-ED dataset records medication reconciliation for emergency department visits. [MIMIC-IV module documentation](https://physionet.org/content/mimiciv/3.1/#data-description) · [MIMIC-IV-ED medication reconciliation](https://mimic.mit.edu/docs/iv/modules/ed/medrecon.html)

We included the home-use condition to limit scoring to patients who had a relevant drug to withhold or an established basal insulin regimen to continue. Mediator can also encode rules based entirely on inpatient records. Using inpatient criteria for these actions would change which admissions are scored, so the portability assessment retained the original definitions. We revised the portability language in the Background, Methods, and Discussion. Supplementary Appendix S10 reports mapping effort and scoring coverage. The clinical outcome analyses remain based on Kineret.

**Location in the revision** Background, Methods (“Study design and data source”), Discussion, and Supplementary Appendix S10 (“MIMIC-IV portability assessment”) for item 3. Supplementary Appendix S12 (“Crosswalk to international inpatient guidelines”) and Table S20 for items 1–2 [final page and line numbers].

### R1.13 — Eligible denominators

**Response** Table 2 now gives scored admissions and opportunities for every recommendation. Withholding antidiabetic drugs after hypoglycemia applied in 44 of 48,354 admissions (101 opportunities), which explains its wide interval. The other low-frequency rules were reducing bolus insulin after hypoglycemia (418 admissions), withholding high-risk antidiabetic drugs on admission (714), the SGLT2-group rule (2,265), and continuing home basal insulin (2,283).

**Location in the revision** Table 2 [final page and line references].

### R1.14 — Trapezoid example and binary insulin rule

**Response** Thank you. The hypothetical example has been replaced with a rule from the knowledge base. For patients established on basal insulin at home, a first inpatient basal dose within 36 hours of admission scores 1, credit declines linearly to 0 at 48 hours, and a dose at 42 hours scores 0.5. We now state in Methods that insulin after hyperglycemia is the exception. It is defined by overlap between a meal window and elevated glucose, so each opportunity scores 1 or 0, consistent with Table S1. The admission-level value for this rule is the mean of these binary opportunity scores.

**Location in the revision** Methods, “Guideline adherence assessment” [final page and lines].

### R1.15 — Common scale for mortality ORs

**Response** We report both the unadjusted and adjusted analyses of whole-admission adherence per 0.1-point increase on the same sample of 48,316 admissions. The ORs were 0.829 (95% CI 0.809–0.850) and 0.827 (0.805–0.849), respectively. With one admission per linked death, the corresponding ORs were 0.824 (0.804–0.844) and 0.821 (0.800–0.844).

**Location in the revision** Supplementary Appendix S11 (“Whole-admission associations and submitted propensity-weighted comparisons”) [final page, lines, and table/figure identifiers].

### R1.16 — Sparse mortality bin and nonmonotonic gradient

**Response** We removed the statement. The 11% figure came from a bin of about 200 admissions. In the revised data, the two lowest bins hold 4 and 50 admissions. Mortality was 8.2–8.5% across the bins from 0.34 to 0.62, 6.0–6.1% from 0.62 to 0.81, 4.4% from 0.81 to 0.91, and 2.6% (95% CI 2.1–3.0) above 0.91, among 4,495 admissions. We now describe the gradient as nonmonotonic and give the bin denominators and intervals in the figure legend.

**Location in the revision** Results and Figure 2 [final page and line references].

### R1.17 — Guideline authorship and traceability

**Response** The clinical authors wrote the 2023 position paper and encoded it, so the fidelity review was not independent of the guideline's authors. A prose guideline does not map line by line onto computable rules: encoding it meant choosing time windows, frequencies and credit thresholds that the text leaves to clinical judgment. To let readers judge these choices, Table S1 now has a column stating, for each recommendation, what the guideline asks, and the Appendix S3 text identifies the operational definitions as our encoding choices. The validation of the knowledge base against patient records is described in Answer 1.1.

**Location in the revision** Supplementary Appendix S3 and Table S1 [final page and line references].

### R1.18 — Ketoacidosis, troponin, and hyperosmolality definitions

**Response** (1) The ketoacidosis outcome is defined by coding: a ketoacidosis diagnosis or observation code. The submitted definition also had a laboratory path (pH ≤7.3, bicarbonate ≤10 mEq/L and intravenous insulin), but it identified no admission that was not already coded: all 682 events were coded (643 by both diagnosis and observation code, 39 by diagnosis alone). We have therefore removed the laboratory path from the definition. This changes no event and no estimate, and the ketone question no longer applies.

(2) Troponin measurements were normalized to a common unit during preprocessing, and the threshold is 600 ng/L. The measurements come from cardiac troponin T (OMOP concept 3019800) and cardiac troponin I (OMOP concepts 3033745 and 3021337) assays. We now state the unit and the assays in the definition.

(3) We now use “hyperosmolality” throughout the manuscript and supplement. “Hyperosmolar hyperglycemic state” is retained only as the name of the clinical syndrome.

**Location in the revision** Supplementary Appendix B (“Operational definitions”), Discussion (“Limitations”) [final page and line references].

### R1.19 — Cohort composition and overlap

**Response** Supplementary Appendix S11 now stratifies the cohort by period and hospital, with age, sex, length of stay, documented diabetes, insulin exposure, linked deaths and missingness. Documented diabetes fell from 53.8% of admissions before publication to 16.5% after, at every hospital, and diagnosis records available to the abstraction fell in parallel (84.2% to 51.2%). A screen for diagnosis codes that appear after publication but were absent from our concept mappings found none, so the shift reflects the patient sample rather than lost codes. Admissions entering on glucose criteria alone rose from 46.2% to 83.5%, and early hyperglycemia from 68.9% to 90.1%. Because early hyperglycemia makes the harder insulin recommendations applicable, we repeated the temporal analyses with the case mix held at its prepublication distribution (Answer 1.10). Any inpatient insulin was administered in 19,822 of 48,354 admissions (41.0%): basal in 14,367, bolus in 7,739 and intravenous in 882. Insulin type by hospital and period is shown in Appendix S11. Diabetes type and department are not available in the extract. We also now state in Methods that data access was limited to approximately 30,000 patients meeting the diabetes or hyperglycemia criteria, all of whose eligible admissions were included; the 29,577 patients in the cohort are this sample, and admissions per period depend on how these patients were admitted.

Of 29,577 people, 17,002 had admissions before publication, 11,201 after, and 1,672 in both periods; 3,046 were admitted only in the intervening months. The two period totals therefore exceed the cohort by the people counted in both, and the intervening-only group accounts for the rest.

**Location in the revision** Table 1, Supplementary Appendix S11, Supplementary Figure S1, and Discussion (“Limitations”) [final page and line references].

### R1.21 — Figure P values and start date

**Response** Figures 1 and 2 were regenerated from the revised analysis. P values are reported as P<.001, the Figure 1 axis starts in August 2022, the first month with data at all six hospitals, and both figures show 95% CIs. Figure 2 now uses the same 48,316 admissions as the mortality ORs (Answer 1.9), and a new bottom panel shows the mortality falsification analysis (Answer 1.5). The submitted Figure 4 (recurring components) moved to the Supplement, and the new Figure 4 shows the within-admission insulin analysis (Answer 1.4).

**Location in the revision** Figures 1 and 2 [final page and line references].

### R1.22 — Glucometrics, CMS measures, and basal–bolus evidence

**Response** We added a Background sentence citing glucometrics (Goldberg et al. 2006) and the CMS hospital-harm measures for severe hypoglycemia (CMS816) and severe hyperglycemia (CMS871), noting that these measure glycemic outcomes rather than whether the expected care occurred. The Discussion now cites RABBIT 2 (Umpierrez et al. 2007): the lowest-scoring processes in our data are the insulin decisions with the strongest trial support.

**Location in the revision** Background, Discussion, and references [final page, lines, and table/figure identifiers].

## Reviewer 2

### R2.1 — Concurrent control for the publication comparison

**Answer 2.1** We agree that the two-period comparison could reflect changes in care already underway. We made three changes.

First, each hospital's prepublication trend is now the reference (Answer 1.10). The pooled level change at publication was −0.31 percentage points (95% CI −1.50 to 0.89), with a slope change of +0.12 points per month (0.01 to 0.22).

Second, we added a controlled interrupted time series against care processes the guideline does not address, recorded in the same hospitals and EHR over the same months: potassium, hemoglobin and albumin measured in the first 24 hours. All three controls rose at publication (level changes +2.35, +1.50 and +3.74 points), more than the overall score did (+0.84, −0.02 to 1.71, in pooled monthly means without hospital fixed effects). The difference between score and control showed no guideline-specific increase (−1.51, −0.66 and −2.89 points). The rise in the overall score coincided with changes shared by unrelated processes and cannot be attributed to the guideline.

Third, we compared individual recommendations against the same controls. Glucose monitoring on admission rose by 6.57 points (4.29 to 8.85) with a slope change of +0.37 per month (0.20 to 0.54), and routine glucose monitoring by 5.03 points (3.33 to 6.73) with +0.27 per month (0.18 to 0.35). The controls showed smaller level changes and no change in slope (+0.04 to +0.05, all intervals including 0). With October 2023 as the breakpoint, the level changes were similar and the monitoring slope changes smaller (0.21 and 0.16 per month, intervals including 0). Monitoring is the one area where the data show a change at publication beyond the concurrent trend.

The controlled comparison does not depend on the change in case mix (Answer 1.10). With the prepublication mix held fixed, the overall score rose by 2.37 points at publication and the controls by 3.12, 2.12 and 2.95; the score-minus-control changes were −0.75 (−2.41 to 0.90), +0.25 (−1.14 to 1.63) and −0.58 (−3.82 to 2.66).

We revised the objective to “characterize changes in adherence around formal guideline publication” and interpret all estimates as changes around publication, not its effect.

The 2023 position paper updated a 2009 national protocol. Five of the 14 assessed recommendations were new in 2023: glucose monitoring during corticosteroid therapy, creatinine measurement on admission, withholding SGLT2 inhibitors, repaglinide and sulfonylureas, discontinuing antidiabetic agents after hypoglycemia, and discontinuing agents with high hypoglycemia risk on admission. For the last, the 2009 protocol continued home oral therapy when glucose was controlled and intensified oral or insulin treatment otherwise. The 2023 paper also changed the weight-based basal dose. The remaining eight recommendations, including both glucose monitoring recommendations, restated 2009 practice. Training to align all six hospitals on a single protocol began with publication in September 2023, and the descriptive comparison excludes the following year (August 2023–July 2024) as the adoption period. The rise in glucose monitoring beyond the controls is consistent with this alignment of an existing recommendation. We now state this in Methods, and Table 2 marks the new and revised recommendations.

**Location in the revision** Objective, Methods (“Temporal analysis”), Results, Figure 1, Discussion, and Supplementary Appendix S11 [final page and line references].

### R2.2 — Clinical relevance and novelty

**Response** We agree that the recommendations are established, and we have revised the Background to state the contribution more precisely. What is unknown is how consistently each recommendation is carried out in routine care and which care processes account for the gap. Chart review cannot answer this across a national network, and outcome-based measures such as the CMS glycemic harm measures do not identify which process was missed. Measuring each recommendation separately and at scale also makes it possible to ask which recommendations relate to complications in routine care. Within the same admission, days with protocol-consistent insulin were followed by lower glucose and fewer hyperglycemic days, and among admissions with early hyperglycemia adherence was associated with lower mortality, an association not seen for unrelated care processes. Trials such as RABBIT 2 evaluated treatment strategies, not individual recommendations.

The revised analyses show why this granularity matters. The same composite score was associated with less or more later hyperglycemia depending on whether glucose-monitoring components were included (Answer 1.6). At the recommendation level, the associations were interpretable: insulin after hyperglycemia followed its indication, while adherence to the hypoglycemia-response recommendations was associated with fewer subsequent days below 70 mg/dL (4.4 fewer per 100 monitored days). A composite would have hidden both.

**Location in the revision** Abstract, Background, Results, and Discussion [final page and line references].

### R2.3 — Confounding by severity, indications, and contraindications

**Response** We agree. The revision adds pre-exposure measures of glycemic severity, home medications, steroids, renal function and prior utilization to the weighting model (Answer 1.5), with balance below 0.001 SMD after entropy balancing. It also adds an event-anchored design in which covariates are measured before the hyperglycemic event that makes the insulin recommendations applicable, and E-values for every estimate. Treatment indication is precisely what the event-anchored results expose: insulin after hyperglycemia was associated with more later hyperglycemia because insulin follows persistent hyperglycemia. We added two analyses aimed at indication and severity. Comparing days within the same admission holds the patient fixed, and there insulin adherence was followed by lower glucose and fewer hyperglycemic days (Answer 1.4). In the mortality model, care processes the guideline does not address went with higher, not lower, mortality, and adjusting for them did not change the diabetes estimate (Answer 1.5). Contraindications, goals of care and acute severity beyond laboratory values remain unmeasured, and the modest E-values (1.6–1.9) show that a moderately strong unmeasured confounder could account for the outcome associations. We therefore present all outcome estimates as associations and no longer interpret them as effects of adherence.

**Location in the revision** Methods (“Statistical analysis”), Supplementary Appendix S11, and Discussion (“Limitations”) [final page and line references].

## Additional changes identified during revision

(1) The submitted outcome models used outcome-specific admission windows and excluded admissions with an event before the cutoff; this is now stated, and the submitted tables, with the whole-admission mortality models, are retained in Supplementary Appendix S11 for reference. (2) The submitted Firth models median-imputed missing QA aspects with indicators (Answer 1.4). (3) The submitted mortality count mixed admission- and person-level denominators (Answer 1.9). (4) An earlier audit counted only intravenous insulin; the corrected exposure is in Answer 1.19.

Sincerely,

Shahar Oded, on behalf of the authors
