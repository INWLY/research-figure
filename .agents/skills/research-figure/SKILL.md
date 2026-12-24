---
name: research-figure
description: >-
  Design, build, audit and typeset publication-grade ML/AI scientific figures,
  plots, clean method diagrams, complex model architectures, LaTeX tables and
  PyTorch pseudocode. Built on Zhuang Liu Lab @ Princeton's figure-guide (CC BY 4.0)
  and Kaiming He's visual restraint: Scanning Test, Arial/Helvetica sans-serif
  default, caption-matched print sizes, landscape round-tick plots, pure-black
  borderless-arrow diagrams (anti-AI-HTML-slop), zero-vertical-rule MAE/booktabs
  tables, vector PDF export, and automated audits (check_svg.py --figure-guide,
  check_latex_table.py, validate_zlab_plot, html_to_pdf.py).
  科研绘图、论文配图、模型框架图、实验可视化、三线表、图注排版。
---

# Research Figure

> **The Scanning Test (`figure-guide`):** A reader should understand your paper's core claims and conclusions solely by scanning the key figures and tables — at most glancing at captions, ideally **without reading body text**.

Start every deliverable from three anchors: (1) the single reader question, (2) the checked data or forward-pass code behind it, and (3) its **final placed width** (`3.25 in` single column, `6.875 in` double column). Resolve all paths relative to this skill directory.

## 1. Choose the Right Guide

Read only the guide relevant to the current task:

| Task | Guide | Key Scripts & Templates |
|---|---|---|
| **Canonical rules & audit criteria** (fonts, anti-AI-slop, plots, tables, layout, export) | [Figure-Guide Rules](references/figure-guide-rules.md) | `check_svg.py --figure-guide`, `check_latex_table.py`, `html_to_pdf.py` |
| **Paper planning, opening motivation, captions, layout symmetry & rhythm** | [Paper Figures](references/paper-figures.md) | `paper_canvas.py`, `paper_example.py`, `diagram_explorer.html`, `figure_layout_snippets.tex` |
| **Core method Fig. 1 & complex multi-stream / multiscale / feedback architectures** | [Complex Architectures](references/complex-architecture.md) | `architecture.py` (default Arial), `layered_grounding.py`, `temporal_pyramid.py`, `kaiming_diagram_kit.py`, `paper_arch_kit.py` (opt-in serif), `tikz_diagram.tex` |
| **Matplotlib plots, PCA/t-SNE/UMAP/3D geometry, LaTeX tables & pseudocode** | [Visuals and Tables](references/visuals-and-tables.md) | `kaiming_plot_kit.py` (`apply_zlab_style()`, `plot_zlab_template()`, `set_round_yticks()`, `validate_zlab_plot()`), `mae_comparison_table.tex`, `ablation_subtable.tex`, `results_delta_table.tex`, `algorithm_pytorch.tex` |

For raw CSV/JSONL auditing or paired statistics prior to plotting, use the companion [**`research-taste`**](https://github.com/INWLY/research-taste) skill (`paired_runs.py`).

## 2. Three-Step Workflow

1. **Plan at print size** — Lock placed width (`3.25 in` / `6.875 in`), pick `ZLAB_COLORS` (`#1b76d2`, `#dc8969`, `#483e8c`), keep Fig. 1 simple (full pipeline goes later/appendix), and show concrete data/samples (plus compact PyTorch code if helpful).
2. **Explore & build with `figure-guide` defaults** —
   - For conceptual diagrams, compare **3–4 options side by side** using [diagram_explorer.html](templates/diagram_explorer.html), then export the chosen layout directly to **vector PDF** with `scripts/html_to_pdf.py` (never HTML → PNG → PDF).
   - For plots, call `apply_zlab_style()` + `plot_zlab_template()` + `set_round_yticks()` in `scripts/kaiming_plot_kit.py` (landscape ratio, Arial, round Y-ticks, `#b0b0b0` dashed grid, sharp bars, blue–orange heatmaps).
   - For tables, start from [mae_comparison_table.tex](templates/mae_comparison_table.tex) (zero vertical lines, `\tablestyle`, `\shline`, `x{w}`, bold best value per column only).
3. **Run the Automated Audit Gate & Inspect at 100% Zoom** —

```sh
# 1) Screen SVG font sizes, sans-serif font, pure-black ink & anti-AI-HTML-slop
python scripts/check_svg.py path/to/fig.svg --width 3.25 --caption-pt 8 --figure-guide

# 2) Lint LaTeX table (zero '|', no bold headers/rows, spacing, caption below, decimals)
python scripts/check_latex_table.py path/to/table.tex

# 3) Export HTML layout to true vector PDF (+ optional pdfcrop)
python scripts/html_to_pdf.py diagram.html -o diagram.pdf
```

In Python, call `validate_zlab_plot(fig, ax, plot_kind="line")` on Matplotlib charts. Finally, inspect the rendered PDF/PNG at **100% zoom** for overlaps, clipping, caption alignment, and readability. Never fabricate measurements, error bars, or heatmaps; label synthetic illustrations explicitly.

## 3. Non-Negotiable Defaults (Summary)

- **Sans-serif first**: **Arial / Helvetica** by default (`apply_zlab_style()`, `Architecture(..., serif=False)`). Opt into serif (`apply_paper_serif_style()`, `paper_arch_kit.py`) only when equation-heavy content deliberately calls for it.
- **Caption-matched sizes**: Match ticks, legends, titles, and diagram text to caption size (`~8–9 pt` at print width).
- **Pure-black diagrams**: `#000000` ink, thin borders, short borderless sharp arrows, snug boxes, no pervasive bolding, no ALL-CAPS micro-labels, no gray curved arrows or drop shadows.
- **Zero vertical lines in tables**: `\tablestyle` + `\shline` + `x{w}` + selective bold best-per-column only.
- **Vector PDF always**: `bbox_inches='tight'` / `pdfcrop` / Chrome `--print-to-pdf`. Reserve PNG/JPG for photos, generated samples, and previews.

---

*Attribution: Rules synthesized from [zlab-princeton-internal/figure-guide](https://github.com/zlab-princeton-internal/figure-guide) (Zhuang Liu Lab @ Princeton University, CC BY 4.0) and Kaiming He's research visual standards.*
