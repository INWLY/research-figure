---
name: research-figure
description: >-
  Design, build, audit and typeset publication-grade ML/AI scientific figures,
  plots, method diagrams, complex model architectures, LaTeX tables and PyTorch
  pseudocode. Built on Zhuang Liu Lab @ Princeton's figure-guide (CC BY 4.0) and
  Kaiming He's visual restraint.
  科研绘图、论文配图、模型框架图、实验可视化、三线表、图注排版。
---

# Research Figure

> **The Scanning Test:** A reader should grasp the paper's core claims solely by scanning the key figures and tables—at most glancing at captions, ideally without reading body text.

Lock three anchors before drawing: (1) the single reader question, (2) the checked data or forward-pass code, and (3) final placed width (`3.25 in` single column, `6.875 in` double column). Resolve all paths relative to this skill directory.

## Choose one guide

Read only the guide needed for the current deliverable:

| Deliverable | Guide | Primary tools |
|---|---|---|
| Paper planning, captions, layout symmetry & integration | [Paper layout](references/paper-layout.md) | `paper_canvas.py`, `paper_example.py`, `figure_layout_snippets.tex` |
| Matplotlib plots, embeddings, 3D geometry & plot audits | [Plots](references/plots.md) | `kaiming_plot_kit.py` (`validate_zlab_plot`) |
| Method Fig. 1, side-by-side & complex architectures | [Diagrams](references/diagrams.md) | `diagram_explorer.html`, `html_to_pdf.py`, `architecture.py`, `check_svg.py` |
| LaTeX tables & PyTorch pseudocode | [Tables & code](references/tables-and-code.md) | Table/code templates, `check_latex_table.py` |

For raw CSV/JSONL auditing and paired statistics before plotting, use the companion [**`research-taste`**](https://github.com/INWLY/research-taste) skill (`paired_runs.py`).

## Non-negotiable defaults

- **Sans-serif & caption-matched size:** Default to **Arial / Helvetica**; match ticks, legends, titles, and diagram text to caption size (`~8–9 pt` at print width). Opt into serif only when equations dominate.
- **Vector PDF first:** Export vector PDF + editable source (`bbox_inches='tight'` / `pdfcrop` / `scripts/html_to_pdf.py`; never HTML → PNG → PDF). Reserve PNG/JPG for photos, generated samples, and previews.
- **Zero-slop restraint:** Use pure-black (`#000000` / `#111827`) ink, snug boxes, and short sharp arrows. Ban drop shadows, 3D bevels, ALL-CAPS micro-labels, pervasive bolding, red–green heatmaps, and vertical table lines (`|`).
- **Audit & visual gate:** Run `check_svg.py --figure-guide`, `check_latex_table.py`, or `validate_zlab_plot()`, and inspect a 300-DPI PNG or 100%-zoom PDF preview for overlaps/clipping before delivering.
- **Honesty:** Never fabricate measurements, error bars, or heatmaps; label synthetic illustrations explicitly.

*Attribution: Standards adapted from [zlab-princeton-internal/figure-guide](https://github.com/zlab-princeton-internal/figure-guide) (CC BY 4.0) and Kaiming He's visual methodology.*
