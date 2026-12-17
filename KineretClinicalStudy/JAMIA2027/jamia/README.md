# JAMIA manuscript (revised)

Research and Applications: 4,000-word body, 250-word structured abstract, at most four tables and six figures. Revised counts: body 4,343 words with headings, abstract 247, 2 tables and 4 figures in the main text, 20 tables and 2 figures in the supplement.

## Layout

| Path | Contents |
|---|---|
| `main.tex`, `supplementary.tex` | Manuscript and supplement sources. `main.tex` inputs the section files and `figure-legends.tex`; both share `references.bib` and `jamia.bst`. |
| `main.pdf`, `supplementary.pdf` | Revised clean PDFs, as submitted. |
| `figures/` | The uploaded figures (`Figure 1.png` to `Figure 4.png`, `Figure S1.png`, `Figure S2.png`) and `Figure_captions.txt` (link text, captions, legends, alt text). |
| `results/` | Aggregate VM outputs behind every number, and the scripts that draw Figures 1, 2 and 4. See [results/README.md](results/README.md). Code: Mediator's `analysis/causality_analysis.ipynb`. |
| `revision/` | The revision record: original submission PDFs, marked PDFs with their build wrappers, the [response letter](revision/RESPONSE_TO_REVIEWERS.docx), the decision letter, the cohort note, and `JAMIA_revision_submission.zip` as uploaded. |

## Build

From this directory, with [tectonic](https://tectonic-typesetting.github.io):

```sh
tectonic -c minimal main.tex
tectonic -c minimal supplementary.tex
tectonic -c minimal -Z search-path=. revision/marked.tex
tectonic -c minimal -Z search-path=. revision/marked_supplementary.tex
```

The marked builds define `\JAMIAmarked`, which shows the red [R…] tags the response letter cites by page and line. The committed PDFs are the submitted ones. Builds from these sources match them in text and line numbers; only the figure pages differ, because the figures are now the uploaded PNGs rather than the earlier vector copies.
