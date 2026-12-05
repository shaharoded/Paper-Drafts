# Revision analysis results

These files contain aggregate revision results. Transcriptions preserve the precision displayed in the author's screenshots. The original Kineret CSVs and score caches are on the VM.

| File | Source and coverage |
|---|---|
| [Combined run summary](revision_e1va3c4s_summary.txt) | `revision_e1va3c4s` notebook prints. Includes the cohort check, publication-level changes, same-scale mortality, and corrected pooled estimates at 24, 48, and 72 hours. |
| [48-hour outcomes report](revision_e1va3c4s_outcomes.txt) | `REPORT = 'outcomes'` screens from the completed run. Includes absolute risks, paired monitoring results, eligibility, balance, and continuous-score and onset sensitivities. |
| [Earlier supporting runs](reviewer1_supporting_runs.txt) | Supplied outputs from meal and weight sensitivity, applicability, archived monitoring, and mortality reconciliation. Additional audited counts appear in [Appendix S9](../../supplementary.tex) and the [cohort flow source](../../figures/cohort-flow.tex). |
| [MIMIC-IV portability audit](r1_12_3_mimic_iv_portability.txt) | Read-only queries of the local MIMIC-IV Mediator database, with component scoring coverage and source mapping details. |

## Retrieve additional results

Run `publication`, `components`, `cohort`, or `figures` via the [print helper](../../../../../../Mediator/analysis/revision/print_causality_revision_results.py). Set `run` to the corresponding directory for a newer run. The current VM run directory is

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
