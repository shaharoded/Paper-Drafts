# Thesis defense deck

Live, editable deck: https://claude.ai/artifact/1myBdZshqHb1hhcJ1GztR3 (private, share from the page).
Export to .pptx / PDF from the page's Share › Export.

- `deck.json`: slide order, sections, fonts (same index the live deck uses)
- `slides/*.html`: one file per slide, exactly as published; speaker notes in each `<aside>`
- `images/`: every figure the deck uses; `images/blobs.json` maps each `/_blob/<id>` in the slides to its file
- `tools/preview.py`: local preview of the whole deck with notes (`python3 tools/preview.py` writes `preview.html`, open it in a browser)
- `Thesis Defense.pptx`: PowerPoint export of the live deck (deck fonts: Fraunces, Manrope)

Figure sources: `embedding_umap_mimic.png` is `INTERVenE/AAAI2027/.../LaTeX/images/embedding_umap.pdf` rendered to PNG; `kineret_window_sensitivity.png` and `embedding_umap_kineret.png` are from `KineretPrediction/AIIM2027/figures/`; the rest come from `Thesis/content/images/` (two cropped, `pipeline_novsm.png` is the pipeline figure without "VSMs").

## Republishing to a new Slides artifact

The `/_blob/<id>` links only resolve inside the artifact that holds those uploads. To rebuild in a new deck: create a Slides artifact, upload the files listed in `images/blobs.json` as its assets, replace each old id in `slides/*.html` with the id the upload returns (and update `blobs.json`), then publish `deck.json` and `slides/` under `project/`.

Snapshot of 2026-12-01: 48 main slides + 10 backup. Restructured per supervisor review: methods hold INTERVenE end to end, studies are evaluation modes with their ablations, paper status on each study.
