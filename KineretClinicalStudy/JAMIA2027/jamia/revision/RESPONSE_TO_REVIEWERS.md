# Response to the editor and reviewers

> Working draft, November 24, 2026. Bracketed fields are prompts for verified results and final page/line references. The section and table names below are intended destinations. Adapt the format to the supervisor’s example when available and remove this note before submission.

**Manuscript ID** amiajnl-2026-021137

**Title** Automated, Component-Level Assessment of a National Inpatient Diabetes Guideline: Adherence and Its Association with Hospitalization Complications Across Six Hospitals

Dear Dr. Bakken, Associate Editor, and Reviewers,

Thank you for reviewing our manuscript. Your comments identified two questions central to its interpretation. How closely do the automated scores agree with the care documented in source charts? And how much can the temporal comparison tell us about changes around guideline publication?

[Summarize the completed validation and temporal analyses in two sentences, including the principal result and its implication. Add one sentence on any correction that materially changed the outcome estimates.]

## Associate Editor

### Editorial priorities — Validation and the pre–post comparator

**Response (draft)** For the temporal comparison, we use the prepublication
trends of the same hospitals as the historical reference. Several recommended
practices were already recorded before the guideline was formalized in
September 2023. We revised the objective to describe changes around
publication and use segmented regression to estimate departures from the
earlier trend. See Answers 1.10 and 2.1.

The pooled estimate for the immediate change at publication was −0.31 percentage points (95% CI −1.50 to 0.89). [Add the chart validation update and slope estimates.]

**Location in the revision** Abstract, Methods, and Discussion [final page, lines, and table/figure identifiers].

## Reviewer 1

### R1.1 — Validate the 14 recommendations against stratified chart review

**Comment 1.1** “The adherence scores were not validated against chart review. Please audit a stratified sample of admissions across hospitals and score ranges, and report agreement for each recommendation.”

**Answer 1.1** During protocol development, we jointly reviewed individual cases after the system had graded them. This was an iterative, unblinded review. We did not collect separate reference ratings on a scoring sheet, so we cannot calculate per-recommendation agreement from this work.

> Author follow-up: Discuss with the supervisor whether a new stratified chart audit is feasible and finalize the response and manuscript limitations accordingly.

**Location in the revision** [Add the final Methods and Limitations locations after the audit decision.]

### R1.2 — Meal timing, fasting, nutrition support, insulin records, and default weight

**Answer 1.2** The insulin rule uses a scheduled meal window to define a scoring opportunity. A window qualifies when it overlaps a high-glucose interval. The rule assigns four hours of modeled coverage after a qualifying insulin record and scores zero if no coverage interval overlaps the eligible window. High glucose outside any such window carries no additional missed-dose penalty. Actual intake and fasting status were unavailable, so a zero can include clinically appropriate withholding.

We rescored the same random sample of 250 admissions under five schedules. The original ±2-hour window yielded a mean score of 0.174 across 210 eligible admissions. Shifting all assumed meals one hour earlier or later gave means of 0.152 and 0.199, respectively. Keeping the original meal times and changing the window to ±1 or ±3 hours gave means of 0.130 and 0.178. The narrower window produced the largest paired change (−0.045 among 209 admissions). Across schedules, 51.4–53.6% of eligible admissions scored zero. The assumed schedule affected the magnitude of the score, while the low mean persisted across the schedules tested.

For the default-weight sensitivity, we replayed the basal dose component in a separate random sample of 500 scored admissions. Of 128 admissions with a weight-normalized dose, five required the 81-kg default (25 of 419 doses). Replacing 81 kg with the observed weight quartiles of 65, 75, and 88 kg changed the overall mean by +0.00097, +0.00042, and −0.00041, respectively. Each alternative changed four admission scores. Among the five admissions that used the default, the corresponding mean scores were 0.749, 0.694, and 0.611, compared with 0.652 at 81 kg. Thus, the sample mean was insensitive to the default, while scores for individual admissions could depend on it. Appendix S7 also reports the measured-weight and pre-dose measured-weight subsets.

Insulin data are administration records, not orders. Inpatient drug records in Kineret are documented administrations (drug types 32818 and 32833), and each carries the administration timestamp used by the rule. NPO status and nutrition support were not modeled because the extract contains no structured record of either. A zero for a meal window can therefore include insulin appropriately withheld from a fasting patient, and we state this in the Limitations.

**Location in the revision** Discussion, “Limitations,” and Supplementary Appendices S6 (meal timing) and S7 (default body weight). [Add locations for remaining items and final page/line numbers.]

### R1.3 — Home medications and the SGLT2 discontinuation score

**Answer 1.3** A clinician records chronic medications at admission. We used the corresponding Kineret drug type (32865) to ascertain documented home use and drug types 32818 and 32833 to identify inpatient administrations. We have clarified the scope of the rule previously labeled "SGLT2 discontinuation." The protocol groups SGLT2 inhibitors, repaglinide, glimepiride, glyburide, and glipizide for withholding throughout hospitalization. Among admissions with documented home use of a drug in this group, a score of 1 means that no administration of any drug in the group was recorded during the stay. This interpretation assumes complete recording of inpatient administrations. We agree that formulary practice can produce the same observation. Kineret contains no record of the clinician's decision or reason for withholding a drug, so we cannot distinguish deliberate discontinuation from formulary practice.

**Location in the revision** Methods, "Abstraction input". Results and Table 2, "Withholding selected home drugs throughout stay". Supplementary Table S1, corresponding rule description. [Add final page and line references.]

### R1.4 — Applicability, early glycemia, and missing features

**Answer 1.4 (draft)** All admissions met the study criteria through documented diabetes or qualifying hyperglycemia. Every admission with an evaluable score could attain 1. However, the clinical situations observed during an admission determine which recommendations contribute to its average. To examine this concern we distinguish the number and identity of scored recommendations from adherence to each recommendation among admissions in which it was scored.

Among 48,352 admissions still hospitalized after 48 hours, 39,666 had early qualifying hyperglycemia, 8,606 had measured glucose without qualifying hyperglycemia, and 80 had no valid early measurement. The first two groups had medians of six and four scored patterns over the stay (IQRs 6 to 7 and 4 to 5), and mean adherence of 0.674 and 0.770. Insulin after hyperglycemia contributed to 38,537/39,666 versus 1,802/8,606 scores. Substituting pooled pattern means while retaining each admission's pattern mix gave group means of 0.664 and 0.839. Appendix S8 also reports opportunities closed by hour 48.

In the submitted Firth pipeline, QA aspects with more than 95% missing values were excluded. Retained aspects were median-imputed, and missingness indicators were generated for model fitting. An indicator could therefore capture the absence of a scored opportunity.

We added a primary fixed 48-hour analysis, supported by 24- and 72-hour analyses, in which scores came from opportunities completed by the landmark. We included recorded early hyperglycemia in the pooled propensity model and estimated associations by early hyperglycemia stratum using the same pooled score threshold. The primary pooled OR was 1.239 (95% CI 1.177–1.304) for later recorded hyperglycemia and 1.227 (1.169–1.287) for severe hyperglycemia. The maximum post-weighting standardized mean difference was 0.083 for the four pooled glycemic models. The shared propensity model used for those four outcomes in the early hyperglycemia stratum did not converge at 48 hours. Appendix S8 reports this limitation and gives the estimates at all three landmarks.

The primary mortality OR was 0.996 (95% CI 0.918–1.081) using linked death dates and 0.977 (0.899–1.063) with one admission per linked death. We revised the abstract, discussion, and conclusion to reflect the higher odds of recorded glycemic events and the near-null 48-hour mortality association. We now state that the effect of implementation on clinical outcomes remains uncertain.

**Location in the revision** Statistical analysis, Results (“Association with outcomes after accounting for early hyperglycemia”), Discussion, Conclusion, and Appendix S8. [Add final page and line references.]

### R1.5 — Propensity covariates, balance, and residual severity differences

**Response (draft)** The primary pooled propensity models included age, sex, hospital, comorbidity score, and a recorded hyperglycemia event before the landmark. The 24-hour models exclude the comorbidity summary because it may contain information through hour 48. Maximum post-weighting standardized mean differences at 48 hours were 0.083 in each pooled glycemic model and 0.073 for linked mortality. [Add the detailed balance, overlap, and early severity sensitivity results from the aggregate tables.]

**Location in the revision** Statistical analysis, balance table, and Discussion [final page, lines, and table/figure identifiers].

### R1.6 — Monitoring in glycemic outcome models

**Response (draft)** In the primary 48-hour analysis, removing all glucose-monitoring components left 34,530 scored admissions, compared with 42,583 in the model excluding routine glucose monitoring only. The association with each of the four recorded glycemic outcomes was positive under both score definitions. Appendix S8 gives the estimates and intervals. [Add the paired comparison on admissions with both scores available.]

**Location in the revision** Methods, Table 3, and sensitivity analyses [final page, lines, and table/figure identifiers].

### R1.7 — Continuous exposure and dose–response

**Response** We agree, and we have removed the statement. Propensity methods extend to continuous exposures (Hirano and Imbens 2004; Fong, Hazlett and Imai 2018). We retain the median split only for comparison with the submitted analysis. We added a continuous analysis: logistic outcome regression with the same covariates, reporting the OR per 0.1-point increase in adherence, standardized risks at the 25th and 75th score percentiles, and a piecewise-linear dose–response curve with knots at the score quartiles. [Add the continuous estimates after the R1.4 stratified rerun.]

**Location in the revision** Statistical analysis and outcome results [final page, lines, and table/figure identifiers].

### R1.8 — Eligibility based on post-cutoff information

**Response (draft)** We re-established eligibility using diabetes diagnoses or qualifying glucose measurements recorded by the landmark. The numbers eligible were 44,141 at 24 hours, 47,357 at 48 hours, and 38,913 at 72 hours. [Add documented-diabetes subgroup estimates and the breakdown by entry route.]

**Location in the revision** Cohort methods, flow diagram, and subgroup results [final page, lines, and table/figure identifiers].

### R1.9 — Mortality counts, repeat attribution, and cohort flow

**Answer 1.9 (draft)** We reproduced the 9.58% in Table 1 as 2,834 of 29,577 people with at least one death-linked admission. The corresponding admission-level rate was 3,000 of 48,354 (6.20%). Table 1 now gives both numerators and denominators. Figure 2 includes 3,009 death-linked admissions among 48,450 scored admissions (6.21%). Its displayed bins include 3,007 among 48,425 admissions after the exclusion of two sparse bins.

We reproduced all three Table S2 mortality counts. The archived 24- and 48-hour models used 50,536 admissions, including 2,182 outside the Table 1 cohort. Both had 3,130 positive admissions. The 72-hour model had 2,793 positive admissions among 50,199. All 337 lost positive admissions had a discharge-stamped death marker between hours 48 and 72. Only eight of these admissions had a linked death timestamp in the same interval. We have clarified this distinction in Methods and Appendix S9.

The original rule linked 156 person and death timestamp pairs to more than one admission, producing 165 additional links. In a sensitivity assigning each death to one admission, the rate changed from 2,992/48,318 (6.19%) to 2,834/48,318 (5.87%). We excluded 36 admissions with conflicting linked death timestamps from both calculations. The single-admission rule prioritized the stay containing the death, followed by the most recent eligible discharge within 30 days.

Supplementary Figure S1 shows the sequential cohort eligibility counts and
the separately constructed populations for Figure 2 and Table S2.

We refit mortality using the linked death timestamp and estimated the one-admission-per-death sensitivity in the same analytic sample. At 48 hours the pooled OR was 0.996 (95% CI 0.918–1.081) under the original attribution rule and 0.977 (0.899–1.063) with one admission per death. The 24- and 72-hour analyses are reported in Appendix S8.

**Location in the revision** Methods, “Cohort definition” and “Outcome definitions,” Table 1, Figure 2 legend, and Supplementary Figure S1 in Appendix S9, “Mortality count and attribution audit.” [Add final page and line references.]

### R1.10 — Pre-existing trend, hospital heterogeneity, and repeat admissions

**Answer 1.10 (draft)** We included the monthly series from August 2022
through December 2025, including the months between the original two
comparison periods. We modeled changes in level and slope at formal
publication in September 2023, using the earlier trend as the reference.
We fit pooled and hospital-specific models with uncertainty estimates
accounting for monthly serial correlation. We also used October 2023 as the
first full postpublication month and assessed sensitivity to repeat
admissions in admission-level models clustered by patient.

The pooled immediate level change at September 2023 was −0.31 percentage
points (95% CI −1.50 to 0.89). Hospital-specific point estimates ranged
from −2.94 to +1.20 percentage points. Barzilai Medical Center had the
largest estimated increase (+1.20, 95% CI 0.55 to 1.85). [Add the full
hospital-level estimates, prepublication trends, slope changes, and sensitivity results.]

**Location in the revision** Temporal analysis methods, Figure 1, and hospital-level results [final page, lines, and table/figure identifiers].

### R1.11 — Absolute risks and hypoglycemia results

**Response** [Give absolute risks and differences per 1,000 with intervals. Explain the differing exposures, windows, and outcomes behind the correlation and ORs and report aligned estimates.]

**Location in the revision** Results, Tables 3–4, and Discussion [final page, lines, and table/figure identifiers].

### R1.12 — International recommendations and portability

**Response** (1–2) [Crosswalk of the 14 recommendations to ADA Standards of Care and Endocrine Society guidance, with threshold differences, in a new supplementary table.]

(3) We tested whether the same knowledge base could generate scores on the MIMIC-IV v3.1 extract prepared for our separate INTERVenE study (Oded et al., under review). The extract contained 57,078 ICU-linked adult admissions lasting 48 hours to 14 days. It required a coded diabetes diagnosis or at least two laboratory glucose measurements in the first 48 hours and excluded gestational diabetes. The MIMIC-IV eligibility criteria therefore differ from those used for the Kineret outcome analyses.

We retrospectively estimated **1–2 hours of AI-assisted mapping work**. We used AI to identify candidate mappings from the source dictionaries and their coding vocabularies. The adapter linked ICD-9/10 diagnoses, MIMIC-specific laboratory and chart item codes, and recorded medication administrations to Mediator concepts. It also harmonized units and distinguished actual event times from administrative timestamps assigned to billing diagnoses.

After mapping, Mediator generated scores for **10 of the 14 components**. The remaining components require preadmission medication reconciliation. The MIMIC-IV hospital and ICU modules used here lack a dedicated structured record of home medication use. The separate MIMIC-IV-ED dataset records medication reconciliation for emergency department visits. [MIMIC-IV module documentation](https://physionet.org/content/mimiciv/3.1/#data-description) · [MIMIC-IV-ED medication reconciliation](https://mimic.mit.edu/docs/iv/modules/ed/medrecon.html)

We included the home-use condition to limit scoring to patients who had a relevant drug to withhold or an established basal insulin regimen to continue. Mediator can also encode rules based entirely on inpatient records. Using inpatient criteria for these actions would change which admissions are scored, so the portability assessment retained the original definitions. We revised the portability language in the Background, Methods, and Discussion. Supplementary Appendix S10 reports mapping effort and scoring coverage. The clinical outcome analyses remain based on Kineret.

**Location in the revision** Background, Methods (“Study design and data source”), Discussion, and Supplementary Appendix S10 (“MIMIC-IV portability assessment”) for item 3. [Add the crosswalk location for items 1–2 and final page and line numbers.]

### R1.13 — Eligible denominators

**Response** [Give eligible admissions per recommendation and the count underlying the wide interval after hypoglycemia.]

**Location in the revision** Table 2 and supplementary opportunity counts [final page, lines, and table/figure identifiers].

### R1.14 — Trapezoid example and binary insulin rule

**Response** Thank you. The hypothetical example has been replaced with a rule from the knowledge base. For patients established on basal insulin at home, a first inpatient basal dose within 36 hours of admission scores 1, credit declines linearly to 0 at 48 hours, and a dose at 42 hours scores 0.5. We now state in Methods that insulin after hyperglycemia is the exception. It is defined by overlap between a meal window and elevated glucose, so each opportunity scores 1 or 0, consistent with Table S1. The admission-level value for this rule is the mean of these binary opportunity scores.

**Location in the revision** Methods, “Guideline adherence assessment” [final page and lines].

### R1.15 — Common scale for mortality ORs

**Response (draft)** We report both the unadjusted and adjusted analyses of whole-admission adherence per 0.1-point increase on the same sample of 48,316 admissions. The ORs were 0.829 (95% CI 0.809–0.850) and 0.827 (0.805–0.849), respectively. With one admission per linked death, the corresponding ORs were 0.824 (0.804–0.844) and 0.821 (0.800–0.844).

**Location in the revision** Mortality results [final page, lines, and table/figure identifiers].

### R1.16 — Sparse mortality bin and nonmonotonic gradient

**Response** [Give the revised description of the mortality gradient with bin denominators and uncertainty.]

**Location in the revision** Mortality results and Figure 2 [final page, lines, and table/figure identifiers].

### R1.17 — Guideline authorship and traceability

**Response** [Describe authors’ roles in fidelity review, who conducted chart validation, and where each computable rule maps to the Hebrew source.]

**Location in the revision** Methods and recommendation crosswalk [final page, lines, and table/figure identifiers].

### R1.18 — Ketoacidosis, troponin, and hyperosmolality definitions

**Response** (3) We now use “hyperosmolality” throughout the manuscript and supplement. “Hyperosmolar hyperglycemic state” is retained only as the name of the clinical syndrome. [Items 1 and 2: add the ketoacidosis justification, ketone availability and the troponin assay and units after the cohort printout and source documentation.]

**Location in the revision** Outcome definitions and supplementary phenotype specifications [final page, lines, and table/figure identifiers].

### R1.19 — Cohort composition and overlap

**Response** [Report period- and site-specific characteristics, insulin exposure, diabetes type, departments, and missingness. Give exact counts of people appearing in both comparison periods and only in the intervening period.]

**Location in the revision** Table 1, cohort flow diagram, and stratified supplement [final page, lines, and table/figure identifiers].

### R1.21 — Figure P values and start date

**Response** [Identify regenerated figures and verify the P-value format and August 2022 axis start.]

**Location in the revision** Figure 1 and affected figures or legends [final page, lines, and table/figure identifiers].

### R1.22 — Glucometrics, CMS measures, and basal–bolus evidence

**Response** We added a Background sentence citing glucometrics (Goldberg et al. 2006) and the CMS hospital-harm measures for severe hypoglycemia (CMS816) and severe hyperglycemia (CMS871), noting that these measure glycemic outcomes rather than whether the expected care occurred. The Discussion now cites RABBIT 2 (Umpierrez et al. 2007): the lowest-scoring processes in our data are the insulin decisions with the strongest trial support.

**Location in the revision** Background, Discussion, and references [final page, lines, and table/figure identifiers].

## Reviewer 2

### R2.1 — Concurrent control for the publication comparison

**Answer 2.1 (draft)** We agree that the two-period comparison could reflect
changes in care already underway. Our historical comparison uses each
hospital's prepublication trend to estimate the trajectory against which
later adherence is compared. The guideline formalized practices that were
already observed to varying degrees before September 2023. We therefore
revised the objective to “characterize changes in adherence around formal
guideline publication.” Other changes coinciding with publication could
also affect adherence, so we interpret the segmented estimates as changes
around publication.

The pooled level change at formal publication was −0.31 percentage points (95% CI −1.50 to 0.89). [Add the slope estimates and sensitivity results.]

We added two concurrent comparisons. First, a controlled interrupted time series against care processes the guideline does not address, recorded in the same hospitals and EHR over the same months (potassium, hemoglobin and albumin measured in the first 24 hours). Changes shared with these processes reflect secular or documentation trends rather than the guideline. Second, within the guideline, we compare recommendations that the 2023 position paper introduced or changed with recommendations that restated existing practice; the latter act as a within-hospital comparison series. [Add both results from Table 11 of the R1.4 notebook run.]

> Author follow-up: ask the clinical co-authors which of the 14 recommendations were new or changed in the 2023 position paper and which restated earlier practice, and whether anything about local rollout (order sets, training, dates by hospital) should be pointed out here.

**Location in the revision** Objective, temporal analysis, Figure 1, and Discussion [final page, lines, and table/figure identifiers].

### R2.2 — Clinical relevance and novelty

**Response** We agree that the recommendations are established, and we have revised the Background to state the contribution more precisely. What is unknown is how consistently each recommendation is carried out in routine care and which care processes account for the gap. Chart review cannot answer this across a national network, and outcome-based measures such as the CMS glycemic harm measures do not identify which process was missed. Measuring each recommendation separately and at scale also makes a second question answerable: which established recommendations matter most for complications in routine care. Trials such as RABBIT 2 evaluated treatment strategies, not individual recommendations. [Add a concrete example from the component-level results after the R1.4 rerun.]

**Location in the revision** Abstract, Background, and Discussion [final page, lines, and table/figure identifiers].

### R2.3 — Confounding by severity, indications, and contraindications

**Response** [Describe added pre-exposure covariates, balance and overlap, remaining unmeasured factors, and changes to the interpretation of weighted associations.]

**Location in the revision** Statistical analysis, balance supplement, and Discussion [final page, lines, and table/figure identifiers].

## Additional changes identified during revision

[Report verified differences between the submitted description and executed analysis, including landmark windows and the use of missingness indicators when constructing scores. Give the original and revised estimates, affected tables, and exact manuscript locations. Cross-reference related reviewer responses.]

Sincerely,

[Corresponding author], on behalf of the authors
