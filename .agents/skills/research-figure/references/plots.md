# Scientific Plots & Visual Audits (Matplotlib)

Use this guide for quantitative plots, convergence curves, Pareto frontiers, ablations, heatmaps, embeddings, and 3D geometry. Run `research-taste` (`scripts/paired_runs.py`) first when starting from raw CSV/JSONL logs.

## 1. Choose the view by reader question

| Reader's question | First view | Check |
|---|---|---|
| Does the effect repeat? | Signed paired dots + zero line + mean | Pair IDs, failures, dispersion, independent `n` |
| Where does ranking flip? | Per-stratum effects or sweep on shared scale | Support on both sides, observed vs. projected crossing |
| Do A and B interact? | Two lines across other factor, all 4 cells | Difference of differences on declared scale |
| Does it use less compute? | Quality vs. measured cost; mark target | Prep/tuning/amortization; time vs. FLOPs vs. steps |
| Distinct failure mode? | Paired residuals, disagreements, sorted matrix | Comparable denominators, counts, selection rule |

Prefer position on a common axis. Use bars from zero for magnitudes, signed bars around zero for changes, and dots for zoomed ranges. Keep adverse cases visible.

## 2. Plot standards

- **Landscape aspect ratio** for line/scatter plots (e.g., `3.25 × 2.1 in`)—never portrait, avoid square.
- **Manual round Y-ticks:** Call `set_round_yticks(ax)` or pass explicit clean values (`30, 50, 70`), never auto ticks like `30.3, 71.1, 96.9`.
- **Sharp rectangular bars** (no rounded corners) and faint dashed gridlines (`#b0b0b0`, `lw=0.6`, `--`).
- **Colorblind-safe palettes:** Use `ZLAB_COLORS` (`#1b76d2`, `#dc8969`, `#483e8c`) or `LOOPMAX_PALETTE`. For heatmaps, use blue–orange or perceptually uniform ramps—**never red–green**. Preserve meaning in grayscale via markers, linestyles, or direct labels.

## 3. Presets & primitives (`scripts/kaiming_plot_kit.py`)

Default to one of two sans-serif presets:
- **Single-panel line/bar (`apply_zlab_style()`):** `#000000` spines/text, dashed `#b0b0b0` grid, `ZLAB_COLORS`, `plot_zlab_template()`, boxed legend (`#d0d0d0`).
- **Multi-panel empirical suites (`apply_loopmax_style()`):** `LOOPMAX_PALETTE` (burgundy `#8B1E29`, steel `#2B4C7E`/`#4E79A7`, sage `#4E8A6B`, sand `#D9A756`, plum `#7D679E`), `#1F2937` spines, `#CBD5E1` dashed grids, `pdf.fonttype=42`.
  - Key primitives: `plot_error_band` + `add_zoom_inset(connector_style="dotted")`, `plot_pareto_frontier(hollow_markers=True)` + `annotate_compute_savings()`, `plot_ablation_delta(row_bands=True, show_baseline_tag=True)`, `plot_distance_matrix(divider_style="solid")`, `plot_embedding_projection(borderless=True, bins=120, smooth_sigma=3.2)`, `plot_umap_manifold`, `plot_scaling_speedup`, `plot_grouped_bars_academic`, `plot_stacked_decomp`, `plot_radial_metric_bars`, `plot_dot_whisker_broken`, `plot_pca_biplot`, `plot_neural_geometry_3d`.
- *Opt-in only:* `apply_kaiming_style()` (minimal top/right-spine-free diagnostics) and `apply_paper_serif_style()` / `MORANDI_PALETTES` (equation-heavy serif figures).

## 4. Automated audit & anti-toy-plot checks

Run `validate_zlab_plot(fig, ax, plot_kind="line"|"scatter"|"bar")` in Python—it catches portrait ratios, non-round Y-ticks, serif defaults, red–green colormaps, `<6.5 pt` text, and dense marble-ring scatter dots. Before delivering:

- **Scatter density:** For `N ≥ 250`, use `edgecolors="none"` micro-dots (`s ≈ 5–7`), reserving hollow rings for sparse frontiers.
- **KDE contours:** High-grid Gaussian KDE (`bins=120, smooth_sigma=3.2`) with soft alpha wash and at most one light outer contour.
- **Heatmaps:** Real or hierarchically structured matrices—never uniform TV-static noise.
- **Labels:** Prefer direct curve labels with white halos (`_text_halo`) over boxed legends when clean; inspect at 300 DPI / 100% zoom for collisions/clipping.
- **Numeric honesty:** Use `pp` for absolute percentage-point deltas (`80% → 82%` = `+2 pp` or `+2.5%` relative). Check log values are positive and logit bounds lie strictly in `(0, 100)`. Report PCA explained variance from the fitted PCA only; note t-SNE/UMAP/3D projection caveats before claiming cluster separation.
