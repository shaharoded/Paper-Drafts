# Results archive

Aggregate outputs behind the numbers in the revised paper, plus the scripts that draw Figures 1, 2 and 4. The code for every analysis is in Mediator's `analysis/causality_analysis.ipynb` (Part 2, sections R1 to R9); each transcript below names its section. Transcripts record the notebook file and commit that produced them, before the revision notebooks were merged into that single notebook.

These files contain aggregate revision results. Transcriptions preserve the precision displayed in the author's screenshots. The original Kineret CSVs and score caches are on the VM.

| File | Source and coverage |
|---|---|
| [Within-admission and falsification](coauthor_supporting_analyses_vm_section_e.txt) | Section R4, cells E to I (`coauthor_supporting_analyses_vm_section_{e..i}.txt`): Figure 4, Appendix S11.2. Sections A to D are earlier checks not cited in the paper. |
| [Figure 1 and 2 data](revision_e1va3c4s_figures/README.md) | Section R2. `plot_figures.py` redraws `figures/Figure 1.png` and `Figure 2.png`; [plot_within_admission.py](plot_within_admission.py) redraws `Figure 4.png` from the R4 transcripts. |
| [Event-anchored VM refit](r1_04_event_anchored_vm_refit.txt) | Section R3. Kineret VM screenshots after the estimator update. Contains current Tables 3–12, the earlier combined-run reports, and the corrected R1.19 insulin counts. |
| [Event-anchored VM results](r1_04_event_anchored_vm_results.txt) | Section R3. Kineret VM screenshots. Includes input coverage, cohort counts, complete Tables 1–5, and Table 6 with two cropped rows marked. |
| [Combined run summary](revision_e1va3c4s_summary.txt) | Section R1, run `revision_e1va3c4s`. Includes the cohort check, publication-level changes, same-scale mortality, and corrected pooled estimates at 24, 48, and 72 hours. |
| [48-hour outcomes report](revision_e1va3c4s_outcomes.txt) | Section R1.6, `REPORT = 'outcomes'` screens from the completed run. Includes absolute risks, paired monitoring results, eligibility, balance, and continuous-score and onset sensitivities. |
| [Earlier supporting runs](reviewer1_supporting_runs.txt) | Sections R5 (meal times), R6 (default weight), R7 (applicability) and R8 (mortality reconciliation). The archived-monitoring block (R1.6) came from a notebook not cited in the paper and since removed. Additional audited counts appear in [Appendix S9](../supplementary.tex) and [Figure S1](../figures/Figure%20S1.png). |
| [MIMIC-IV portability audit](r1_12_3_mimic_iv_portability.txt) | Section R9. Read-only queries of the local MIMIC-IV Mediator database, with component scoring coverage and source mapping details. |
| [Cohort composition VM results](r1_04_cohort_composition_vm.txt) | Section R3. Tables 14 and 15 from the initial composition run and the whole-admission fixed-mix follow-up with recorded early HYPER. |

## Event-anchored notebook table index

These are the numbers printed by the notebook. Each link points to the matching `TABLE N.` heading in the transcript.

| Table | Notebook title | VM transcript |
|---|---|---|
| 1 | 48h landmark population by early glycemic status (R1.4 items 1 and 3) | [First run](r1_04_event_anchored_vm_results.txt#L44), 39 rows |
| 2 | Event-anchored populations (anchor = first HYPER or first HYPO, up to day 12) | [First run](r1_04_event_anchored_vm_results.txt#L86), 39 rows |
| 3 | Insulin recommendations vs glycemic outcomes, HYPER-anchored (primary) | [Refit](r1_04_event_anchored_vm_refit.txt#L23), 63 rows |
| 4 | Sensitivity of the HYPER-anchored estimates (R1.5, R1.7, R1.8) | [Refit](r1_04_event_anchored_vm_refit.txt#L93), 21 rows |
| 5 | 48h landmark, early-HYPER stratum (R1.4 items 2 and 3) | [Refit](r1_04_event_anchored_vm_refit.txt#L122), 36 rows |
| 6 | 48h landmark, no-early-HYPER stratum | [Refit](r1_04_event_anchored_vm_refit.txt#L163), 48 model rows and 10 covariate diagnostics |
| 7 | Hypoglycemia-response recommendations vs recurrent hypoglycemia, HYPO-anchored | [Refit](r1_04_event_anchored_vm_refit.txt#L233), 20 rows |
| 8 | Non-glycemic outcomes and mortality, 48h landmark, by early glycemic status | [Refit](r1_04_event_anchored_vm_refit.txt#L259), 42 rows |
| 9 | Covariate balance for the primary fit (R1.5): insulin after hyperglycemia, HYPER-anchored | [Refit](r1_04_event_anchored_vm_refit.txt#L310), 27 covariate rows and both effective sample sizes |
| 10 | Component screen: each recommendation vs each outcome (R2.2, R1.11) | [Refit](r1_04_event_anchored_vm_refit.txt#L346), 62 rows |
| 11 | Interrupted time series by recommendation, with non-guideline process controls (R1.10, R2.1) | [Refit](r1_04_event_anchored_vm_refit.txt#L415). [40 pooled fits](r1_04_event_anchored_vm_refit.txt#L419), [41 months](r1_04_event_anchored_vm_refit.txt#L463), [18 hospital-control fits](r1_04_event_anchored_vm_refit.txt#L509) |
| 12 | Ketoacidosis definition and troponin units (R1.18) | [Refit](r1_04_event_anchored_vm_refit.txt#L531). Concepts, source overlap, event-window labs and [24 troponin site-year rows](r1_04_event_anchored_vm_refit.txt#L562) |
| 13 | Saved reports from the combined revision run | [Saved reports](r1_04_event_anchored_vm_refit.txt#L591). [112 R1.10 ITS rows](r1_04_event_anchored_vm_refit.txt#L595), [five R1.19 summaries](r1_04_event_anchored_vm_refit.txt#L712), [56 R1.13 denominator rows](r1_04_event_anchored_vm_refit.txt#L865), [source inventory](r1_04_event_anchored_vm_refit.txt#L929), [figure reports](r1_04_event_anchored_vm_refit.txt#L966), and [corrected insulin counts](r1_04_event_anchored_vm_refit.txt#L1063). |
| 14 | Cohort composition over time | [VM results](r1_04_cohort_composition_vm.txt). Sections A–F include three periods, 41 months, and 18 hospital-period rows. [Recorded HYPER counts](r1_04_cohort_composition_vm.txt#L170) were supplied in the follow-up. |
| 15 | Composition-robust interrupted time series (R1.10, R2.1) | [Initial fits](r1_04_cohort_composition_vm.txt#L99), 44 fits and 14 period-mean rows. [Fixed-mix follow-up](r1_04_cohort_composition_vm.txt#L166) covers whole-admission scores before and after, September 2023 ITS, and reference-cohort coverage with and without early HYPER. |

## Retrieve additional results

Run `publication`, `components`, `cohort`, or `figures` with the print cell, section R1.6 of Mediator's `analysis/causality_analysis.ipynb`. Set `run` to the corresponding directory for a newer run. The current VM run directory is

```text
/home/jovyan/workspace/notebooks/code/mediator-deploy/backend/data/analysis/causality_revision/revision_e1va3c4s
```

| Report | Original aggregate artifacts |
|---|---|
| `publication` | `whole_admission/hospital_interrupted_time_series.csv` contains pre- and postpublication slopes, changes in level and slope, and both model specifications at both breakpoints. |
| `components` | `48h/weighted_models.csv`, `48h/component_firth.csv`, and `48h/component_firth_audit.csv` contain component associations and fit diagnostics. Corresponding outputs may also be available at 24 and 72 hours. |
| `cohort` | `whole_admission/table1_*.csv`, `table2_scored_denominators.csv`, `patient_period_overlap.csv`, `clinical_concept_inventory.csv`, `source_field_availability.json`, and `ketoacidosis_source_overlap.csv` if present. |
| `figures` | `whole_admission/figure1_monthly_site_scores.csv`, `figure2_mortality_score_bins.csv`, and `figure2_adjusted_mortality_curve.csv` contain the plot inputs. The updated PNGs are in the same directory. |
| Additional outcomes | Each landmark folder contains `weighted_models.csv`, `covariate_balance.csv`, `continuous_models.csv`, `continuous_score_risk_curves.csv`, `hypoglycemia_aligned_comparison.csv`, `entry_and_early_glycemia.csv`, and `score_patterns.csv`. |

Keep any further aggregate outputs alongside these files with the run ID, report name, and origin recorded here. Patient-level caches stay on the VM.
