# Scientific figures, tables and algorithms

> Synthesizes Kaiming He's minimal diagnostic aesthetic with practical font, plot, table, and export standards adapted from Zhuang Liu Lab @ Princeton's [figure-guide](https://github.com/zlab-princeton-internal/figure-guide) (CC BY 4.0).

For a model framework, motivation figure, experimental composite or manuscript, start with [figure design](paper-figures.md). Use [paper_canvas.py](../scripts/paper_canvas.py) for original layouts mixing real examples, vector graphics and plots at physical print sizes.

## Start from the comparison

Write the sentence the reader should be able to check. Identify the comparator, unit, denominator, scope and strongest counterexample. For raw records, run the companion [**`research-taste`**](https://github.com/INWLY/research-taste) skill's `references/data-analysis.md` / `scripts/paired_runs.py` before sketching. For a narrow request, deliver the edited artifact directly.

| Reader's question | First view | Check |
|---|---|---|
| Does the effect repeat? | Signed paired differences, zero line, individual points, mean | Pair identities, failures, dispersion, independent n |
| Where does the ranking flip? | Per-stratum effects or a sweep on a shared scale | Support on both sides, uncertainty, observed vs interpolated crossing |
| Do A and B interact? | Two lines across the other factor, with all four cell estimates | Compute the difference of differences on the declared scale |
| Does a method use less compute? | Performance vs measured cost, mark the common target | Include tuning and amortization when material. Distinguish time, FLOPs and steps |
| Is there a distinct failure mode? | Paired residuals, disagreements, calibration or a sorted matrix | Comparable denominators, case counts and selection rule |
| How does the method work? | Aligned baseline and intervention diagrams | Shapes, shared weights, detached targets and inference path |
| Which exact numbers matter? | A compact table with baseline, signed change and direction | Recompute differences before rounding. Mark ties consistently |

Prefer position along a common axis for precise comparisons. Use bars from zero for magnitudes, signed bars around zero for changes, and dots for a zoomed range. Keep adverse cases visible. Split a dense montage into panels at the final width.

## Typography, aspect ratio & Matplotlib plot standards

- **Default to Arial (or Helvetica) sans-serif** across plots, axes, legends, and diagrams (`apply_kaiming_style()` or `apply_zlab_style()`). Reserve serif/STIX math (`apply_paper_serif_style()`) for deliberately equation-heavy figures where inline math dominates.
- **Match figure text size to the caption.** Legends, ticks, titles, and axis labels should stay close to caption size (slightly larger is fine; much smaller is the most common error). Verify in the compiled PDF at 100% zoom.
- **Landscape rectangles for line and scatter plots.** Make them slightly wider than tall; avoid square layouts and especially avoid portrait orientation.
- **Manually set round Y-axis ticks.** Do not accept awkward auto-generated ticks like `30.3, 71.1, 96.9`; explicitly set clean round values (e.g., `30, 50, 70` or `7.5, 8.0, 8.5`).
- **Sharp rectangular bars** (no rounded corners) in bar charts.
- **Subtle dashed gridlines** behind line/scatter plots help readers track values cleanly.
- **Deliberate, colorblind-safe palettes**:
  - `ZLAB_COLORS` (`#1b76d2` blue, `#dc8969` warm coral, `#483e8c` deep indigo) via `apply_zlab_style()`
  - `PALETTE` (Kaiming muted crimson `#C44E52`, academic blue `#2B6CB0`, teal `#2A9D8F`) via `apply_kaiming_style()`
  - `MORANDI_PALETTES` (`rose_sage`, `sage_mist`, `pastel_editorial`) for multi-class embeddings & PCA biplots
  - **Heatmaps**: use blue–orange or perceptually uniform ramps; **never** red–green. Redundant markers, line styles, and direct labels should preserve meaning in grayscale.

## Build from checked values

- **Default presets (sans-serif Arial/Helvetica first)**:
  - **`apply_loopmax_style()`** — multi-panel Nature / LoopMax editorial preset (`LOOPMAX_PALETTE` with burgundy `#8B1E29`, steel blue `#2B4C7E`/`#4E79A7`, sage `#4E8A6B`, rose `#B84A52`, sand `#D9A756`, plum `#7D679E`; `LOOPMAX_CLUSTER_COLORS`; `LOOPMAX_SEQ_RAMP`; `#1F2937` spines, `#CBD5E1` dashed grids, `pdf.fonttype=42`).
  - **`apply_zlab_style()` + `plot_zlab_template()`** — Zhuang Liu Lab single-panel baseline (`#000000` pure-black spines/text, dashed `#b0b0b0` grid, `ZLAB_COLORS = ["#1b76d2", "#dc8969", "#483e8c"]`, crisp lines/markers, tight cropping `bbox_inches="tight"`).
- **Round Y-axis ticks & automated check**: Call `set_round_yticks(ax)` (or pass explicit round `yticks=[...]`) and run `validate_zlab_plot(fig, ax, plot_kind="line")` to catch square/portrait aspect ratios, awkward auto ticks, serif defaults, red–green colormaps, `< 6.5 pt` text runs, and dense marble-ring scatter dots.
- **Secondary / opt-in presets**:
  - `apply_kaiming_style()` — minimal top/right-spine-free diagnostics with muted academic tokens.
  - `apply_paper_serif_style()` — opt-in Times/STIX serif preset **only** for deliberately math-heavy mechanism diagrams & Morandi suites.
- Key upgraded primitives:
  - `plot_error_band` + `add_zoom_inset(..., connector_style="dotted")` (clean dotted ROI rectangle + `ConnectionPatch` connectors)
  - `plot_pareto_frontier(..., hollow_markers=True)` + `annotate_compute_savings(ax, x_ours, y_ours, x_peer, y_peer)` (hollow white-filled markers + exact log-interpolated FLOPs speedup arrow)
  - `plot_ablation_delta(..., row_bands=True, show_baseline_tag=True)` (alternating `#F5F7FA` bands, `#1F2937` bar outlines, Unicode `−`, white-haloed `Baseline` tag)
  - `plot_distance_matrix(..., divider_style="solid")` (solid white block dividers + `LOOPMAX_SEQ_RAMP` steel-navy colormap)
  - `plot_embedding_projection(..., borderless=True, bins=120, smooth_sigma=3.2)` & `plot_umap_manifold(..., bins=120, smooth_sigma=3.2)` (borderless micro-dots + silky multi-level KDE glow wash)
  - `plot_scaling_speedup`, `plot_grouped_bars_academic`, `plot_stacked_decomp`, `plot_radial_metric_bars`, `plot_dot_whisker_broken`, `plot_pca_biplot`, `plot_neural_geometry_3d`. Use `place_tail_labels` and `add_zoom_inset` sparingly. The `--all` gallery uses synthetic data and wide layouts.

### Anti-Toy-Plot Checklist (visual audit before delivery)

- **No marble-ring scatter dots**: For `N ≥ 250` points, use `edgecolors="none"` and smaller micro-dots (`s ≈ 5–7`) rather than thick white marker rings. Keep hollow rings only for sparse frontiers (`plot_pareto_frontier`) or small target-domain overlays.
- **No peanut KDE rings**: Use high-grid separable Gaussian KDE (`bins=120, smooth_sigma=3.2`) with soft layered alpha washes and at most one delicate outer contour (`0.18`).
- **No TV-static uniform random heatmaps**: Real or synthetic correlation/distance demos should show hierarchical block structure, smooth ordering, or diagonal decay.
- **No cluttered boxed legends when direct labels fit**: Prefer direct family/curve labels with thin white halos (`_text_halo`). Reserve boxed legends for dense multi-series single-panel charts.
- **Zero visual defects at 300 DPI / 100% zoom**: Inspect labels, arrows, ticks, colorbars, and footers visually and re-render until completely collision-free.
- Compute every annotation from the same arrays as the marks. State the reference in a ratio, the threshold, and whether costs are sampled or estimated. A move from 80% to 82% is +2 pp or +2.5% relative. Use `pp` for absolute percentage-point changes. Report uncertainty type, independent unit and `n`. Never infer an interval from a lone mean.
- Check log costs are positive. A logit axis needs percentages and both interval endpoints strictly between 0 and 100. For boundary data use a linear view. Keep a continuous axis by default. If using `plot_dot_whisker_broken`, verify both ranges and mark the gap. Supply a noise floor only if measured.
- For `plot_pca_biplot` supply explained variance percentages from the fitted PCA, or omit them. For `plot_embedding_projection`, `plot_umap_manifold` and `plot_neural_geometry_3d`, describe sampling, fit set, seed, parameters and whether projections share coordinates. Check stability and corresponding original-space metrics before claiming separation. Decorative contours, distances on t-SNE and 3D perspective can mislead.
- Use [paper_arch_kit.py](../scripts/paper_arch_kit.py) for Mathtext mechanism diagrams and [kaiming_diagram_kit.py](../scripts/kaiming_diagram_kit.py) for editable SVG pipelines or tensor grids. Use [architecture.py](../scripts/architecture.py) for paths across stages, gates and feedback. Trace one item end to end. Check token counts, masks and budgets. Mark forward flow, gradient stops and parameter updates distinctly. Draw text and arrows as vectors.

## Table & pseudocode standards

- **Zero vertical lines.** Remove every `|` from tables (following MAE and Kaiming He papers).
- **Spacing & alignment**: Leave comfortable vertical row spacing; give numeric columns equal fixed width (`x{54}`) with centered headers above their numbers.
- **Selective bolding**: Bold **only** the best result in each column—never bold entire rows or headers. Use sentence-case headers.
- **Templates**:
  - [mae_comparison_table.tex](../templates/mae_comparison_table.tex) — MAE/zlab single-column comparison table using `\tablestyle{4pt}{1.1}`, `\shline`, and `x{w}` centered columns.
  - [ablation_subtable.tex](../templates/ablation_subtable.tex) — compact `booktabs` + `subcaption` + `colortbl` multi-subtable grid with gray-highlighted default anchor rows.
  - [results_delta_table.tex](../templates/results_delta_table.tex) — color-coded delta table (`\poscell` blue / `\negcell` rose, inline 95% CI, rotated group headers).
  - [algorithm_pytorch.tex](../templates/algorithm_pytorch.tex) — ~15-line PyTorch pseudocode highlighting 1–3 pivotal lines.
  - [conceptual_side_by_side.svg](../templates/conceptual_side_by_side.svg) & [tikz_diagram.tex](../templates/tikz_diagram.tex) — editable vector diagram templates.
- Replace all demonstration numbers and intervals with checked values or explicit `XX.X` placeholders. Check tensor dimensions through every operation, especially batch size one.

## Verify & export at delivery size

1. **Always export plots and diagrams as vector PDF** (keep editable SVG source and PNG preview). Use `bbox_inches='tight'` in Matplotlib or `pdfcrop` (TeX Live) to strip dead whitespace so figures fill column width cleanly. Reserve raster JPG/PNG for photos and generated visual samples only.
2. Screen the placed width and `figure-guide` rules using [check_svg.py](../scripts/check_svg.py) and [check_latex_table.py](../scripts/check_latex_table.py) from this skill directory (`3.25 in` single column, `6.875 in` double column, or the actual venue width):

```sh
python scripts/check_svg.py path/to/figure.svg --width 3.25 --caption-pt 8 --figure-guide
python scripts/check_latex_table.py path/to/table.tex
```

   For HTML/CSS diagrams, export directly to vector PDF with `python scripts/html_to_pdf.py diagram.html -o diagram.pdf` (never HTML → PNG → PDF).

3. The checker returns nonzero on tiny text or no measurable text. It estimates explicit unscaled sizes only. Inspect the rendered PDF/PNG at 100% zoom with an image or PDF viewer. Check glyphs, contrast, line and symbol separation, overlaps, clipping and panel alignment. Increase type or reflow and render again.
4. Trace a plotted value, interval, annotation and any emphasized exception back to their source. Label synthetic data on the artifact. Record unresolved checks when rendering or data are unavailable.
5. Give a clear, detailed caption (lead with the supported observation, define marks/intervals/settings/exclusions) and return the requested files with reproducible source.

---

**Attribution:** Typography, diagram, plot, table, caption, layout, and export standards adapted in part from [zlab-princeton-internal/figure-guide](https://github.com/zlab-princeton-internal/figure-guide) by Zhuang Liu Lab @ Princeton University (CC BY 4.0), integrated with Kaiming He visual methodology.
