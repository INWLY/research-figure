---
name: research-figure
description: >-
  Design, build, audit and typeset publication-grade ML/AI scientific figures,
  plots, complex model architecture diagrams, LaTeX tables and PyTorch pseudocode.
  Synthesizes Kaiming He visual restraint with Zhuang Liu Lab @ Princeton's
  figure-guide standards (Arial/Helvetica sans-serif default, caption-matched
  print sizes, landscape round-tick plots, crisp pure-black diagrams, zero-vertical-rule
  tables, vector PDF export and print-width inspection). Supports Matplotlib,
  programmatic SVG, HTML-to-vector-PDF, TikZ and booktabs/MAE tables.
  科研绘图、论文配图、模型框架图、实验可视化、三线表、图注排版。
---

# Research Figure

> **The Scanning Test:** In a strong paper, a reader should understand the core claims and conclusions solely by scanning the key figures, tables, and captions—ideally without reading the body text.

Start from the single question the reader should answer with each visual, the checked evidence behind it, and its **final placed width** (e.g., `3.25 in` single column, `6.875 in` double column). Resolve scripts and templates relative to this skill directory.

## Choose the right guide

Read only the guide relevant to the current deliverable:

| Deliverable | Guide | Primary Tooling |
|---|---|---|
| Paper figure planning, opening motivation, layout, captions & rhythm | [Paper figures](references/paper-figures.md) | `paper_canvas.py`, `paper_example.py`, HTML/CSS 3–4 option exploration → vector PDF |
| Simple core method figures & complex multi-stream / multiscale / feedback architectures | [Complex architectures](references/complex-architecture.md) | `architecture.py`, `layered_grounding.py`, `temporal_pyramid.py`, `paper_arch_kit.py`, `kaiming_diagram_kit.py`, `tikz_diagram.tex` |
| Scientific plots, PCA/t-SNE/UMAP/3D geometry, LaTeX tables, pseudocode & print checks | [Visuals and tables](references/visuals-and-tables.md) | `kaiming_plot_kit.py`, `check_svg.py`, `mae_comparison_table.tex`, `ablation_subtable.tex`, `results_delta_table.tex`, `algorithm_pytorch.tex` |

When raw CSV/JSONL experimental logs need unit checks, deduplication, or paired statistics before plotting, use the companion [**`researcher-taste`**](https://github.com/INWLY/researcher-taste-skill) skill (`references/data-analysis.md` and `scripts/paired_runs.py`). When drafting a full paper or section, pair this skill with [**`researcher-taste`**](https://github.com/INWLY/researcher-taste-skill) so prose, equations, tables, and figures stay synchronized.

## Non-negotiable standards

- **Sans-serif clarity by default**: Use **Arial (or Helvetica)** across diagrams and plots (`apply_kaiming_style()` or `apply_zlab_style()`). Reserve serif/STIX math (`apply_paper_serif_style()`) for deliberately math-heavy figures.
- **Match text size to the caption**: Check every tick, legend, annotation, and subscript at the final placed PDF width (100% zoom) and screen SVGs with `scripts/check_svg.py`. Tiny text is the #1 flaw.
- **Landscape plots, round ticks, crisp bars**: Make line and scatter plots slightly wider than tall; manually set clean round Y-axis ticks (never auto ticks like `30.3, 71.1, 96.9`); use sharp rectangular bars and colorblind-safe heatmaps (blue–orange, never red–green).
- **One simple core diagram first**: Keep the main Fig. 1 focused on the core idea; move full multi-row component pipelines to later figures or the appendix. Default diagram text, thin borders, and short borderless sharp arrows to **pure black**; avoid AI-generated HTML clichés (ALL-CAPS labels, pervasive bolding, gray curved arrows, gray text/dividers, heavy drop shadows).
- **Zero vertical lines in tables**: Use `mae_comparison_table.tex` (`\tablestyle`, `\shline`, `x{w}`), `ablation_subtable.tex`, or `results_delta_table.tex`. Bold only the best result per column.
- **Vector PDF export & visual self-critique**: Export plots and diagrams as **vector PDF** (with `bbox_inches='tight'` or `pdfcrop`), plus editable SVG and PNG preview. Inspect the rendered image visually before finishing. Never invent measurements, error bars, or heatmaps; label synthetic illustrations explicitly on the artifact.
