# Paper Figure Planning, Captions & Layout

Use this guide when planning visuals for a manuscript, writing captions, aligning multi-figure pages, or mixing real samples with plots.

## 1. Material check & content essentials

Inspect the manuscript, existing figures, model forward pass, configs, loss, evaluation scripts, exported predictions, and run tables first. Keep a brief internal note per visual: one reader question, source file, fixed controls, and intended observation. Reuse valid existing figures.

- **Concrete examples:** Include real dataset samples, screenshots, or model outputs—especially for data-centric work.
- **Generation papers:** Image/video/3D generation requires visual samples, never numerical tables alone.
- **Compact code:** A few lines of clean PyTorch/pseudocode often replace three paragraphs of prose (see [tables-and-code.md](tables-and-code.md)).

## 2. Composition by purpose

- **Opening / Motivation** — Show the discrepancy before the solution using one pattern:
  - *Aligned counterexample:* Same sample/sequence twice, aligned states, mark only where paths diverge.
  - *Input → failure → intervention:* Paired inputs/outputs with shared crops, outlines, and color scale.
  - *Side-by-side old vs. new:* Left-to-right legacy vs. proposed method with concrete numbers.
  - *Phenomenon & prediction:* Measured diagnostic beside distinguishing prediction (never draw hypothetical gains as data).
- **Model overview** — Keep main **Fig. 1 simple** (core idea/decisive op only); move full multi-row pipelines to a later figure or appendix. Follow [diagrams.md](diagrams.md) for complex branching/feedback.
- **Experiments** — Run raw CSV/JSONL through `research-taste` (`paired_runs.py`) first. Share axes for comparable quantities; plot individual points or repeat uncertainty when available. For qualitative grids, lock IDs, crop, transform, zoom, and color scale, and include an adverse case. Only plot reported aggregates if run-level data is absent.

## 3. Captions

- **Detailed, self-contained:** Lead with the main takeaway, define marks/colors/error bars, and state key settings—never half-line stubs.
- **Style & placement:** Use `\captionsetup{font=footnotesize,position=bottom}` (or `font=small` if venue requires). Place captions **below** both figures and tables by default, tune vertical gaps, and proofread after final edits.

## 4. Page layout, alignment & rhythm

- **Full-width hero figures:** One row conveys one concept. Do not squeeze a hero visual beside an unrelated ablation.
- **Proximity:** Place floats within **half a page** of first text mention (early framing Figs. 1–2 may sit ahead). Reference **every** figure and table in body text.
- **Secondary figures:** Share a row (two per row) or use `wrapfigure` when a narrow visual fits naturally beside prose.
- **Side-by-side symmetry:** Center the gap on the page (do not let wide Y-ticks shift the pair right), align vertical centers, keep titles symmetric (both or neither), and match caption first lines/lengths. Use [figure_layout_snippets.tex](../templates/figure_layout_snippets.tex).
- **Variety & rhythm:** Mix line plots, bars, heatmaps, qualitative samples, and diagrams. Interleave floats across the paper; avoid two consecutive text-only pages.

## 5. Multi-panel canvas & integration

- **`scripts/paper_canvas.py`:** Physical-point top-left origin (`495 pt` = `6.875 in`, `234 pt` = `3.25 in`). Place inputs (`image`, `tokens`, `stack`, `matrix`), connect `block`/`junction` via ports (`.e`, `.west`, `.n`, `.s`, `.port("w", frac)`), pass explicit waypoints to `arrow()`, embed Matplotlib axes with `plot()`, and call `save()` to preflight labels and export PDF/SVG/PNG.
- **`scripts/paper_example.py`:** Reference end-to-end layout script (`uv run --with matplotlib --with numpy scripts/paper_example.py --outdir previews/study`). Never reuse its toy data/thresholds in a real paper.
- **Integration:** Save a project-local build script with relative asset paths. Use `graphicx` (`figure`/`figure*`, unique `\label`, prose `\ref`) in LaTeX, or alt text + nearby caption + callout in Markdown. Inspect at final print width and 100% zoom. Flag missing data explicitly—never insert broken links or empty placeholders.
