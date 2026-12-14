# Cohort before and after publication: diagnosis documentation and hyperglycemia

Before = admissions from August 2022 to July 2023. After = admissions from August 2024 to December 2025. The intervening year is left out. Cells show count (percent of the period's admissions). Counts marked ≈ are computed from the printed percentage. Source files are in `results/`.

## 1. Study cohort (admissions in the paper)

| | Before | After |
|---|---|---|
| Admissions | 21,605 | 16,182 |
| **Documented diabetes** (diagnosis flag) | 11,615 (53.8%) | 2,674 (16.5%) |
| Any diabetes diagnosis record available to the abstraction | ≈18,191 (84.2%) | ≈8,285 (51.2%) |
| Entered on diagnosis only | 6,441 (29.8%) | 859 (5.3%) |
| Entered on diagnosis and glucose | 5,174 (23.9%) | 1,815 (11.2%) |
| Entered on glucose only (no documented diabetes) | 9,990 (46.2%) | 13,508 (83.5%) |
| **Hyperglycemia** event starting in the first 48 h (Mediator) | 14,876 (68.9%) | 14,573 (90.1%) |
| Hyperglycemia event at any time in the stay (Mediator) | 16,034 (74.2%) | 15,087 (93.2%) |
| Glucose entry criterion met (2 readings ≥180 mg/dL 2–24 h apart, or one ≥250), whole stay | ≈15,167 (70.2%) | ≈15,324 (94.7%) |
| **Severe hyperglycemia**: any reading ≥250 mg/dL, whole stay | ≈11,170 (51.7%) | ≈10,955 (67.7%) |
| Glucose tests in the first 48 h (mean per admission) | 20.5 | 26.9 |
| Linked death within 30 days | (5.1%) | (8.3%) |

## 2. All eligible adult inpatient admissions (before any diabetes criterion)

This is the pool the cohort is drawn from, so it shows the documentation change without the cohort's entry rules.

| | Before | After |
|---|---|---|
| Eligible admissions | 48,814 | 46,572 |
| Diabetes code recorded in the admission | ≈9,206 (18.9%) | ≈2,405 (5.2%) |
| Diabetes diagnosis flag | ≈11,613 (23.8%) | ≈2,674 (5.7%) |
| Chest pain code (unrelated admission diagnosis) | ≈4,138 (8.5%) | ≈1,809 (3.9%) |
| Hypertension code (unrelated chronic diagnosis) | ≈10,578 (21.7%) | ≈9,817 (21.1%) |
| Distinct diagnosis codes per admission (mean) | 4.97 | 4.35 |
| Glucose entry criterion met | ≈15,162 (31.1%) | ≈15,322 (32.9%) |
| Same, at the before-period testing level | | (26.5%) |
| Glucose tests in the first 48 h (mean per admission) | 14.4 | 17.4 |
| Entered the cohort | 21,605 (44.3%) | 16,182 (34.8%) |

## 3. Reading

- Diabetes codes fell by about three quarters across all eligible admissions, and chest pain codes by about half, while hypertension codes did not change. This points to a change in how admission diagnoses were documented, which shaped the composition of our sample.
- The share of admissions meeting the glucose entry rule barely moved (31.1% to 32.9%), and more testing does not explain the cohort change.
- Inside the cohort, the loss of documented diabetes shifted entry to the glucose route (46.2% to 83.5% glucose only), so the after-period cohort is more hyperglycemic on admission (68.9% to 90.1% with a hyperglycemia event in the first 48 h).
- **Correcting the distribution should improve the results, which are already significant as they stand.** The after-period sample holds more admissions with early hyperglycemia, which makes the hardest insulin recommendations applicable, so it pulls the after-period adherence down. With the case mix held at its prepublication distribution, adherence rose 6.04 percentage points from before to after, against 2.05 observed. A corrected sample would move the observed results toward the adjusted ones. The adherence–complication associations compare admissions, or days within an admission, regardless of period, so they do not depend on the distribution.
