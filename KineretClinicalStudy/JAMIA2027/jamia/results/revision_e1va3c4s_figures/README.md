# JAMIA figure data from `revision_e1va3c4s`

These four aggregate tables were transcribed from the VM output of Mediator's `analysis/revision/Figures_1_2_data_export.ipynb` (commit `4fc91d4`), now section R2 of `analysis/causality_analysis.ipynb`. [plot_figures.py](plot_figures.py) redraws `figures/Figure 1.png` and `Figure 2.png` from these CSVs. The CSVs preserve the printed precision. The repeated July 2024 row at the screenshot boundary appears once.

| CSV | Contents |
|---|---|
| [figure1_periods.csv](figure1_periods.csv) | Whole-admission adherence before publication (August 2022 to July 2023), during the intervening year, and after (August 2024 to December 2025). |
| [figure1_monthly_pooled.csv](figure1_monthly_pooled.csv) | Pooled monthly adherence from August 2022 through December 2025. |
| [figure2_by_linkage.csv](figure2_by_linkage.csv) | Whole-admission adherence by death-linkage status. |
| [figure2_bins.csv](figure2_bins.csv) | Death-linked admissions and rates by adherence bin. |

`n` counts admissions. `people` counts distinct people within a row. Adherence and its confidence limits are on the 0–1 scale. Mortality rates and limits in columns ending in `_pct` are percentages.

The VM's monthly count check passed against the saved run. The monthly and period tables each total 48,354 scored admissions. The mortality tables each total 48,316 admissions, including 2,992 death-linked admissions. Their bin counts and events match the [archived revision bins](../r1_04_event_anchored_vm_refit.txt#L966). The notebook banner's expected counts of 48,450 and 3,009 refer to the [submitted Figure 2 cohort before bin exclusion](../reviewer1_supporting_runs.txt#L65).
