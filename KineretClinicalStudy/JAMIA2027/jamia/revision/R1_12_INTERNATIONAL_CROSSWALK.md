# R1.12 items 1–2 draft: crosswalk to ADA and Endocrine Society

For the clinical authors to check. This becomes a supplementary table and the answer to R1.12 items 1–2.

Sources:

- **ADA:** Standards of Care in Diabetes—2026, Section 16, "Diabetes Care in the Hospital" (Diabetes Care 2026;49(Suppl 1):S339–S355). Recommendation numbers are from the 2026 edition. https://diabetesjournals.org/care/article/49/Supplement_1/S339/163925/16-Diabetes-Care-in-the-Hospital-Standards-of-Care
- **ES 2022:** Korytkowski et al., Management of Hyperglycemia in Hospitalized Adult Patients in Non-Critical Care Settings (J Clin Endocrinol Metab 2022;107:2101–2128). https://www.endocrine.org/-/media/endocrine/files/cpg/6_10_22_final_dgac278.pdf
- **ES 2012:** Umpierrez et al., Management of Hyperglycemia in Hospitalized Patients in Non-Critical Care Setting (J Clin Endocrinol Metab 2012;97:16–38). ES 2022 updated only selected questions, so ES 2012 is cited where 2022 is silent.

| # | Recommendation (Kineret) | ADA 2026 | Endocrine Society | Threshold or parameter difference |
|-|----|------|------|------|
| 1 | Admission glucose monitoring | Point-of-care glucose before meals if eating, every 4–6 h if not (text, "Glucose monitoring"). | ES 2012 1.3: patients without known diabetes and glucose >140 mg/dL monitored for at least 24–48 h. | No conflict. Our 3 or more tests a day matches before-meal testing. Our duration (3 days with diabetes, 2 without) has no explicit counterpart; ES 2012 gives 24–48 h for patients without diabetes. |
| 2 | Routine glucose monitoring | Same text as row 1. | ES 2012 1.3: ongoing testing while glucose >140 mg/dL. | No conflict. |
| 3 | Glucose monitoring during corticosteroids | Glucocorticoid section: daily insulin adjustment with point-of-care monitoring. | ES 2012 5.4.1: start bedside testing in patients receiving glucocorticoids. ES 2012 1.4: monitor at least 24–48 h after starting. | No conflict. Our 2-day window matches ES 2012's 24–48 h. |
| 4 | BMI measurement on admission | No stand-alone recommendation. Insulin starting dose is weight-based (0.3–0.6 units/kg/day), so weight is a required input. | ES 2012 Table 1 and remarks to 4.3.1–4.3.4: starting total daily dose by body weight, 0.2–0.5 units/kg. | **Counterpart as a dosing input.** We encoded weight measurement as its own recommendation because the guidelines' weight-based dose needs it (row 14). |
| 5 | Creatinine measurement on admission | No stand-alone recommendation. ADA 2025 Section 16, insulin therapy text: "there is some evidence that people with renal insufficiency should be treated with lower insulin doses" (Diabetes Care 2025;48(Suppl 1):S321–S334). | ES 2012 Table 1: starting total daily dose lowered to 0.2–0.3 units/kg when GFR <60 mL/min (or age ≥70). | **Counterpart as a dosing input.** Baseline kidney function is needed to choose the starting dose. We encoded its measurement as its own recommendation. |
| 6 | Antidiabetic discontinuation on admission (high hypoglycemia-risk agents) | Insulin preferred (16.8b, 16.9). SGLT2 inhibitors not recommended for glycemic management in hospital (text with 16.11). | ES 2022 7.1: scheduled insulin rather than non-insulin therapy for most patients. | No conflict in direction. Neither names a 72-hour window. |
| 7 | Withholding SGLT2 inhibitors, repaglinide and sulfonylureas throughout stay | SGLT2 inhibitors avoided in severe illness, ketosis and fasting; may continue for heart failure (16.11). | ES 2022 7.1, as row 6. | **Partial difference:** ADA allows SGLT2 inhibitors for heart failure, while our rule credits withholding in all patients. |
| 8 | Basal insulin continuation on admission | Starting dose may be 80% of the home insulin dose (text). Basal and correction insulin required for all hospitalized people with type 1 diabetes, even when not eating (text). | ES 2022 10.3: continue the home scheduled insulin regimen, modified for nutrition and severity of illness. | No conflict. Our rule checks only that basal is given within 36 h, not the dose. |
| 9 | Insulin administration after hyperglycemia | Start or intensify insulin at ≥180 mg/dL confirmed twice within 24 h (16.4b). Correction insulin alone discouraged (16.10). | ES 2022 10.1–10.2: correction insulin, plus scheduled insulin if ≥2 readings ≥180 mg/dL in 24 h. | **Same 180 mg/dL threshold.** Our rule credits correction insulin around meals. It doesn't penalize correction-only regimens, which ADA discourages. |
| 10 | Antidiabetic discontinuation after hypoglycemia | Review and change the treatment plan when glucose <70 mg/dL (16.13). | ES 2012 3.3: modification of glucose-lowering treatment usually necessary below 70 mg/dL. | **Same 70 mg/dL threshold.** ADA and ES leave the action open; ours specifies withholding. |
| 11 | Basal dose reduction after hypoglycemia | 16.13, as row 10. | ES 2012 3.3, as row 10. | Same threshold. ADA and ES give no reduction size; we credit any reduction. |
| 12 | Bolus dose reduction after hypoglycemia | 16.13, as row 10. | ES 2012 3.3, as row 10. | As row 11. |
| 13 | Routine basal dosage (frequency) | Basal or basal-plus-correction plan preferred (16.8b, 16.9). | ES 2022 10.2–10.3. | No conflict. |
| 14 | Routine basal dosage (dose) | Total daily dose 0.3–0.6 units/kg/day, half as basal, so about 0.15–0.3 units/kg basal (text). | ES 2012 Table 1: total daily dose 0.2–0.3 units/kg (age ≥70 or GFR <60), 0.4 (glucose 140–200 mg/dL) or 0.5 (glucose 201–400 mg/dL), about half basal, so about 0.1–0.25 units/kg basal. | **Difference.** Our full-credit daily basal dose is 0.2–0.6 units/kg. The lower bound sits inside both guidelines' basal share; the upper bound is about twice ADA's (0.3). Patients continuing a home basal dose are exempt in our rule and in both guidelines. |

**Glycemic thresholds used in scoring and outcomes**

| Threshold | Kineret | ADA 2026 | Same? |
|------|----|------|---|
| Hypoglycemia | <70 mg/dL | Level 1 <70 mg/dL (16.13) | Yes |
| Severe (clinically significant) hypoglycemia | <54 mg/dL | Level 2 <54 mg/dL (text, "Standard Definitions of Glucose Abnormalities") | Yes |
| Hyperglycemia | ≥180 mg/dL | ≥180 mg/dL for starting or intensifying insulin (16.4b) | Yes |
| Severe hyperglycemia | ≥250 mg/dL | No ADA threshold. The CMS hospital-harm measure (CMS871) uses >300 mg/dL. | No counterpart |
| Persistent hyperglycemia (cohort entry) | Two readings ≥180 mg/dL, 2–24 h apart | ≥180 mg/dL confirmed twice within 24 h (16.4b) | Yes |

## Draft answer to R1.12 items 1–2

Supplementary Table S[x] maps each recommendation to the ADA Standards of Care 2026, Section 16, and to the Endocrine Society inpatient guidelines (2022, and 2012 where 2022 is silent). All 14 have a counterpart in at least one of them. BMI and creatinine measurement on admission are not stand-alone recommendations in either, but both are inputs these guidelines require for insulin dosing: the starting dose is weight-based, and the Endocrine Society lowers it when GFR is below 60 mL/min. The Israeli guideline makes these measurements explicit. The glycemic thresholds match ADA: hypoglycemia <70 and <54 mg/dL, and insulin initiation at ≥180 mg/dL confirmed twice within 24 h. Our severe-hyperglycemia outcome threshold (≥250 mg/dL) has no ADA equivalent. Two parameters differ. The Israeli daily basal dose range (0.2–0.6 units/kg) reaches about twice the ADA basal share (about 0.15–0.3 units/kg), and ADA allows SGLT2 inhibitors to continue for heart failure where our rule credits withholding in all patients. Because the glycemic thresholds coincide, rescoring under ADA parameters would change only [the basal dose component], so we [report it as a sensitivity analysis / describe the difference].
