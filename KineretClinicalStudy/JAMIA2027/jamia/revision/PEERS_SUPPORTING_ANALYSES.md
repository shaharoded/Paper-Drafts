# Supporting analyses: topics for discussion

Four questions came up in our last round. Each topic below states the question, what we ran, what we found and what we need to decide together. Full outputs are in `results/coauthor_supporting_analyses_vm_section_{a,b,c,d}.txt`.

Periods are the paper's: **before** = August 2022 to July 2023, **intervening** = August 2023 to July 2024, **after** = August 2024 to December 2025. Percentages are of admissions unless stated.

---

## Topic 1. Why did the cohort change between periods?

**Question.** After publication the cohort has far fewer patients with documented diabetes and far more who entered on glucose criteria alone. Is that because glucose was measured more often in the first 48 hours (more chances to meet the glucose rule), or because diagnosis codes were recorded less often?

**What we ran.** All 123,388 eligible adult inpatient admissions, *before* applying any diabetes criterion, so the comparison is not shaped by who entered the cohort. We compared glucose testing in the first 48 hours with diagnosis coding. As checkpoints, we used two diagnoses unrelated to the guideline: chest pain, an admission diagnosis like diabetes, and hypertension, a chronic one.

**Findings.**

| All eligible admissions | Before | After | Change |
|---|---|---|---|
| Glucose tests in first 48 h (mean) | 14.4 | 17.4 | +20% |
| Met the glucose entry rule | 31.1% | 32.9% | +1.8 points |
| Same, at the before-period testing level | | 26.5% | |
| Diabetes code in the admission | 18.9% | 5.2% | −73% |
| Chest pain code | 8.5% | 3.9% | −54% |
| Hypertension code | 21.7% | 21.1% | flat |
| Distinct diagnosis codes per admission | 4.97 | 4.35 | −12% |
| Entered the cohort | 44.3% | 34.8% | −9.5 points |

- **Testing does not explain the shift.** Testing rose, but the share meeting the glucose rule barely moved. Had testing stayed at its earlier level, that share would have *fallen* to 26.5%. More testing is not what filled the after-period cohort.
- **Coding does.** Diabetes codes fell by nearly three quarters. Chest pain codes fell by about half, while hypertension stayed flat. That points to a change in how admission diagnoses were recorded, strongest for diabetes, rather than to fewer people with diabetes.
- **Timing.** By month, diabetes codes fall in two steps: August 2023 (18.8% to 11.0%) and June 2024 (8.8% to 5.8%). Chest pain falls at the same points, less steeply.
- **New patients.** Among each person's first admission in the study window, a diabetes code at any earlier time fell from 45.5% (before) to 13.4% (after), and a code at any time in our data fell from 62% to 20%. In the cohort alone, it fell from 89% to 43%. After-period first admissions are, by definition, people not seen earlier, so part of this is genuinely new patients. With the chest-pain drop, coding remains the main driver.
- **Admission counts.** Monthly eligible admissions fall from about 4,200 to about 2,000 between August 2023 and May 2024, and again from July 2025. Anyone who looks at monthly counts will see this.

**To decide.**

1. Use this in the answer on the cohort shift (and Appendix S11): the chest-pain checkpoint and the testing comparison are direct evidence that it is a recording change?
2. Do we show the monthly admission counts, or keep them out of the paper?

---

## Topic 2. Did HbA1c testing change?

**Question.** Did clinicians order HbA1c more often after publication? No reviewer asked this; it is for our own understanding.

**What we ran.** Cohort admissions with an HbA1c during the stay, and with one from 90 days before admission through discharge.

**Findings.**

| | Before | Intervening | After |
|---|---|---|---|
| HbA1c during the stay | 15.4% | 16.7% | 16.0% |
| HbA1c from 90 days before through discharge | 20.1% | 24.9% | 21.8% |
| During the stay, documented diabetes | 18.8% | 19.1% | 20.3% |
| During the stay, no documented diabetes | 11.4% | 15.8% | 15.1% |

- **Overall: essentially no change.** Within each group it rose slightly, but the after cohort has more people without documented diabetes, who are tested less, so the total stays flat.
- **One hospital has almost no HbA1c records** (Gmc, 0% to 2.7% in every period). That looks like a missing data feed, not practice. The other five range from 9% to 31% during the stay, with no clear trend.

**To decide.** Leave it out of the paper? (Recommended: yes, with no reviewer asking.)

---

## Topic 3. Does glucose fall after the first basal insulin dose?

**Question.** Within an admission, compare raw glucose values in the 24 hours before the first inpatient basal dose with the 24 hours and the 24 to 48 hours after.

**What we ran.**

- **Treated group:** 13,986 admissions with readings both before and after the first basal dose.
- **Comparison group:** glucose falls on its own after a peak, so we also took admissions with hyperglycemia that never received basal (22,913). We anchored them at their first hyperglycemia event plus the usual 23-hour delay to a first basal dose.

**Findings (change from the 24 h before, to the 24 h after).**

| | First basal dose | No basal (comparison) |
|---|---|---|
| Mean glucose | 240 to 210 mg/dL (−30) | 223 to 186 mg/dL (−38) |
| Any reading ≥250 | 66.7% to 54.1% | 65.8% to 32.7% |
| Any reading ≤70 | 2.7% to 5.7% | 3.0% to 3.1% |
| Any reading ≤54 | 0.9% to 2.1% | 1.2% to 0.9% |

- **Glucose falls after the first basal dose, but it falls as much or more without basal.** The fall can't be credited to basal. Patients who never get basal are mostly those whose high glucose settles by itself. They were also tested less afterwards (1.6 fewer tests a day vs 0.4), which lowers the chance of catching a high reading.
- **Hypoglycemia doubles after the first basal dose and stays flat without it.** This is the one clear treatment signal.
- The 24 to 48 h window and the split by home basal give the same picture.

**To decide.** Is this worth taking further, for example by matching treated and untreated admissions on their glucose before the anchor? Or do we record it as not answerable with this design and leave it out?

---

## Topic 4. Does insulin adherence on day K lower events on days K+1 and K+2?

**Question.** For each hospital day K (day 1 = first 24 h), take the day's insulin adherence score (insulin on hyperglycemia, routine basal, and the two combined). Does a higher score lower the chance of hyperglycemia, severe hyperglycemia or hypoglycemia on day K+1 or K+2? Run separately for patients with hyperglycemia in the first 48 h (35,835 admissions) and the rest (about 1,400).

**What we ran.** Outcomes are Mediator's event records starting on the outcome day. Outcome days had to fall fully inside the stay and include at least one glucose test. Models were run unadjusted and adjusted for day K's highest glucose, number of tests, day number and whether the same event already occurred on day K.

**Findings.** Higher adherence goes with *more* events the next day, in both groups, at K+1 and K+2, with and without adjustment.

| Next-day risk per 1,000 days, early-hyperglycemia group, combined score | Score 0 | Partial | Score 1 |
|---|---|---|---|
| Hyperglycemia | 615 | 794 | 617 |
| Severe hyperglycemia | 398 | 614 | 414 |
| Hypoglycemia | 16.7 | 21.0 | 38.9 |

Adjusted risk ratio per 0.1 points of the score: 1.01 to 1.02 for hyperglycemia, about 1.02 for severe hyperglycemia, and 1.05 to 1.06 for hypoglycemia.

**Why the result looks backwards.**

1. **Who gets scored.** The insulin score exists only on days insulin was called for. A score of 0 is mostly a single untreated high reading in a milder patient. A full score is mostly a day of persistent high glucose that was treated. The score marks how sick the day was more than whether insulin worked.
2. **The outcome counts new events only.** A hyperglycemia event that starts on day K and continues into day K+1 is not counted on day K+1. Day K+1 events are therefore partly "a new event started", not "glucose was still high". That may be why the partial band looks worst.
3. **The hypoglycemia rise is believable.** More insulin, more lows. It matches Topic 3.

**Rerun on glucose values (cell E).** We replaced the event outcomes with the raw readings on day K+1 and K+2: mean glucose, highest glucose, share of readings ≥180, and any reading ≤70. Each comparison holds day K's glucose fixed: its mean, highest value, share ≥180, any low, number of tests and day number. It is run two ways:

- **Across patients:** a full-adherence day compared with a zero-adherence day in any patient.
- **Within the same admission:** each patient's full-adherence days compared with their own other days, so each patient serves as their own control.

**Within the same admission, full adherence goes with lower glucose the next day, and with more lows.** Across patients it still looks backwards.

| Early-hyperglycemia group (113,809 day pairs, 35,096 admissions), day K+1 | Across patients | Within admission |
|---|---|---|
| Mean glucose | +7.3 mg/dL (+6.1, +8.4) | **−12.3 mg/dL (−14.0, −10.7)** |
| Highest glucose | +22.6 mg/dL (+20.8, +24.4) | **−11.5 mg/dL (−13.8, −9.2)** |
| Readings ≥180 | +4.1 points (+3.5, +4.8) | **−5.6 points (−6.6, −4.6)** |
| Any reading ≤70 | +2.5 points (+2.0, +3.0) | +1.8 points (+1.0, +2.6) |

Differences are for a day-K score of 1 vs 0, with 95% CIs clustered by person.

- **Day K+2:** same pattern, a little weaker. Within admission, mean glucose is −9.0 mg/dL (−10.9, −7.1), readings ≥180 are −3.7 points, and lows are +2.7 points.
- **The group without early hyperglycemia** (about 1,400 admissions) points the same way. Within admission, mean glucose at K+1 is −9.4 mg/dL (−17.9, −0.9). Its other intervals include zero.
- **Raw averages already hint at it.** Next-day mean glucose was 186 mg/dL after full-adherence days, 194 after zero-adherence days and 219 after partial days.

**What it means.** The backwards result came from comparing different patients: those who reach full adherence are sicker. Comparing the same patient's own days, full insulin adherence is followed by about 12 mg/dL lower mean glucose and 6 points fewer readings ≥180 the next day, at the cost of about 2 points more days with a low reading. This matches Topic 3: insulin lowers glucose and raises the risk of lows.

**Caveats for the discussion.**

- This is still observational. Within an admission, what changes between days (a steroid started or stopped, an infection resolving) could drive both adherence and glucose.
- Comparisons within an admission that also adjust for the previous day's glucose can be biased in short stays. A check that drops the day-K glucose adjustment, or uses day number as categories, would show whether the result holds. We have not run it yet.

**To decide.**

1. Is the within-admission result worth bringing into the paper or the letter, for example as support that the insulin patterns measure care that matters? Or does it stay internal? Any wording about what the scores can and cannot show needs agreement first.
2. If it goes in, run the robustness check above first.

---

## Topic 5. Replacing the outcome claims

**The problem.** The submitted outcome results compared *different patients*: those with high adherence vs those with low. Sicker patients get more insulin and also do worse, so that comparison mixes the effect of care with how sick the patient was. Adjusting for everything known at the start of the comparison did not fix it: the insulin result stayed backwards (OR 2.04 for more hyperglycemia) even with perfect balance on those measures, because insulin is given day by day in response to that day's glucose.

**The story we propose, claim by claim.**

| Claim | Design | Status |
|---|---|---|
| Following the insulin recommendations is followed by better glucose | Each admission compared with itself, day by day (cells E, F, G) | Done: next day 12.3 mg/dL lower mean glucose, 5.2 points more readings 70–180, 56 fewer hyperglycemia and 76 fewer severe hyperglycemia days per 1,000; lows up 0.5 points. Glucose SD not reduced |
| Responding to hypoglycemia as the protocol says is followed by fewer lows | Anchored at the first hypoglycemia (in the paper) | Done: 4.4 fewer low-glucose days per 100 monitored days |
| Adherence is associated with lower mortality, specifically for diabetes care | 48 h landmark, early-hyperglycemia group, full adjustment (OR 0.843, in the paper), plus a falsification check with unrelated care processes (cell H) | Passed: 0.843 unchanged after adjusting for the controls; the controls go the other way (OR 1.55); no-early group null (1.04) |
| Composite scores mislead unless split by group and component | Stratified analyses (in the paper) | Done |

**What changed in the paper (F, G, H and I held).**

1. For the insulin recommendations, the within-admission analysis becomes the main glycemic result. The event-anchored ORs stay in Appendix S11 as the comparison that is biased by who needs insulin.
2. The Discussion can state that confounding by indication was shown and handled, not just suspected.
3. Mortality: one main estimate per group (early group 0.843; the group without early hyperglycemia is null, as expected, since its score is mostly monitoring). The wording ceiling: "Among admissions with early hyperglycemia, adherence was associated with lower 30-day mortality after adjustment for severity. This association was not seen for unrelated care processes."
4. The abstract's OR 2.04 sentence is replaced.

**Result.** The rule we set in advance (controls also protective means descriptive only) did not trigger: the controls went with higher mortality. The claim is in the paper at the wording ceiling above.

---

## Topic 6. Figures, and keeping the machine-learning part in the main text

**Firth screen (Figures 3 and 4) stays in the main text.** It is the paper's machine-learning contribution: which individual recommendations recur as predictors across complications, with sensible mortality predictors (age, RDW, dementia, cardiovascular disease) as face validity. Two things to keep it safe from reviewers:

1. Present it as a screen for *which* recommendations matter, not for the *direction* of their effect. The direction is now answered by the within-admission analysis.
2. Methods already disclose that the 24, 48 and 72 h cutoffs set eligibility, while adherence ran to the first event or to discharge. That stays as written.

**New figures from the new analyses (draft).** Each result we lead with should have a picture.

- **Within-admission figure (now Figure 4).** `figures/insulin_within_admission.pdf`: A, next-day mean glucose by day-K adherence band; B, readings in range, high and low by band; C, Mediator event days per 1,000 at K+1 and K+2. Same admission only.
- **Mortality falsification (now Figure 2, panel C).** Diabetes score next to potassium, hemoglobin and albumin, early-hyperglycemia group.

**Decided and done.**

1. Done: the within-admission (dose-response) figure replaces Figure 4 (recurring components). Figure 4's message, that a component's direction differs across outcomes, is what comparing different patients produced, and the new figure answers it. Figure 4 moves to the supplement with one sentence kept in Results. Figure 3 (mortality importance) stays.
2. Done: the mortality falsification is panel C (bottom) of Figure 2, with full tables in Supplementary Table S17.
3. Dose-response (cell I): the bands do not step down. Any protocol-consistent response lowers next-day glucose by 9 to 14 mg/dL versus none, and higher bands add nothing. Lows rise gradually (0.2 to 0.5 points). The paper words it as a threshold, not a gradient. Worth discussing: do we agree with this framing?
