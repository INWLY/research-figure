# Figure & Table Guide (Canonical Rulebook)

> Canonical standards synthesized from [zlab-princeton-internal/figure-guide](https://github.com/zlab-princeton-internal/figure-guide) by Zhuang Liu Lab @ Princeton University (CC BY 4.0), unified with Kaiming He's visual restraint.
>
> Use this document as the **single source of truth** whenever a figure, diagram, plot, table, caption, or layout decision has a trade-off. Specialized mechanics live in [paper-figures.md](paper-figures.md), [complex-architecture.md](complex-architecture.md), and [visuals-and-tables.md](visuals-and-tables.md).

---

## 1. General Principle — The Scanning Test

- A reader should understand your paper's **core claims and conclusions solely by scanning the key figures and tables**, at most glancing at captions and ideally **without reading body text**.
- If a reader has to hunt through prose to understand a main figure, simplify or clarify the figure before polishing the prose.

---

## 2. Font & Print Size (Most Common Mistake)

- **Default to Arial (or Helvetica)** sans-serif for **all** figure text: diagrams, flowcharts, plots, axis labels, ticks, legends, and annotations.
- **Avoid serif fonts (e.g., Times New Roman)** in figures unless you deliberately opt into a clean math-heavy serif preset (`apply_paper_serif_style()` / `Architecture(..., serif=True)`).
- **Match text size to the caption.** Check legends, titles, ticks, axis labels, subscripts, and inline notes at the **final placed PDF width at 100% zoom**. Text may be slightly larger than the caption, never much smaller.
- Screen SVGs automatically before placing:
  ```sh
  python scripts/check_svg.py path/to/figure.svg --width 3.25 --caption-pt 8 --figure-guide
  ```

---

## 3. Content Essentials

- **Show concrete examples** (real dataset samples, environment screenshots, qualitative model outputs), especially for data-centric work.
- **Vision/video/3D generation requires visual samples** — never submit only numerical tables and plots.
- **Include compact PyTorch code or clean pseudocode** for core algorithms (Wanda / MoCo style; see [algorithm_pytorch.tex](../templates/algorithm_pytorch.tex)). A few crisp lines often replace three paragraphs of prose.

---

## 4. Diagrams & Anti-AI-HTML-Slop

- **Express your core idea in one simple figure.** Even for multi-step pipelines, keep the main Fig. 1 focused on the key idea and move the full component-by-component pipeline to a later figure or appendix.
- **Prefer side-by-side comparison** (old method vs. yours, with concrete numbers) so the gain lands immediately.
- **Pure-black default ink**: Set text, borders, and arrows to `#000000` (near-black `#111827` max). Gray is allowed only for secondary elements and must **never** be the darkest ink in the figure — otherwise it looks like a faded webpage, not an academic paper.
- **Do not bold whole categories of text** in diagrams/flowcharts. Bold at most a few isolated words for emphasis.
- **Snug boxes & short, sharp arrows**:
  - Size boxes closely around their text (do not leave wide empty margins on all four sides).
  - Keep arrows short so they roughly span the gap between boxes.
  - Use **thin black borders** around rectangles and **thin, pure-black, borderless, sharp arrows** (no thick outlines or hollow gray curves).
- **Two clean surface alternatives**:
  - **Vero style**: Replace unnecessary dividing lines with soft colored background blocks separated by clean white gaps.
  - **DyT style**: Compact dark background boxes with crisp white text.
- **Close large boxes on all four sides** (e.g., prompt blocks), even when split across pages.
- **Anti-AI-HTML-slop checklist** (flagged automatically by `check_svg.py --figure-guide`):
  - No pervasive `ALL-CAPS` micro-labels (`INPUT`, `ENCODER`, `OBJECTIVE`)
  - No pervasive bolding across every label
  - No gray curved arrows, faded gray text, or gray structural dividers
  - No gratuitous drop shadows (`<feDropShadow>`) or glassmorphism gradients

---

## 5. Plots (Matplotlib)

- **Landscape rectangles for line and scatter plots** — slightly wider than tall (e.g., `3.25 × 2.1 in`). Never square, and especially never portrait.
- **Manually set round Y-axis ticks** (`set_round_yticks()`). Never accept auto-generated ticks like `30.3, 71.1, 96.9`; use clean round values like `30, 50, 70` or `7.5, 8.0, 8.5`.
- **Deliberate, colorblind-safe colors**:
  - Default `ZLAB_COLORS = ["#1b76d2", "#dc8969", "#483e8c"]` via `apply_zlab_style()` / `plot_zlab_template()`.
  - Heatmaps: use blue–orange or perceptually uniform ramps; **never red–green**.
- **Faint dashed gridlines** (`#b0b0b0`, `lw=0.6`, `--`) behind line/scatter plots.
- **Sharp rectangular bars** (no rounded corners) in bar charts.
- **Wanda/zlab baseline style**: Arial, `tick=8 pt`, `label=9 pt`, `legend=8 pt`, `title=9.5 pt`, `lw=2.2`, `ms=6`, `-^`/`-v`/`-o` markers, boxed legend (`edgecolor="#d0d0d0"`). Audit with `validate_zlab_plot(fig, ax)`.

---

## 6. Tables (Zero Vertical Lines)

- **Remove all vertical lines (`|`)** — never write `\begin{tabular}{|l|l|}`.
- **Generous row spacing** using MAE macros (`\tablestyle{4pt}{1.1}`, `\shline`, `x{w}` fixed-width centered numeric columns).
- **Center headers above equal-width numeric columns**; use sentence-case headers.
- **Bold ONLY the best value in each column** — never bold entire rows or header rows.
- **Consistent decimal precision** within each numeric column.
- Lint automatically with:
  ```sh
  python scripts/check_latex_table.py path/to/table.tex
  ```
  See [mae_comparison_table.tex](../templates/mae_comparison_table.tex).

---

## 7. Captions

- **Detailed captions for key figures and tables** — never leave a core result with a half-line stub. Lead with the main takeaway, define marks/colors/error bars, and state key settings.
- **Smaller than body text**: `\captionsetup{font=footnotesize,position=bottom}` (or `font=small` if required by the venue).
- **Below both figures and tables** by default; manually tune vertical spacing above and below captions.
- Proofread every caption after final edits.

---

## 8. Layout, Alignment & Symmetry

- **Full width for key figures**: One row conveys one concept. Do not squeeze a hero figure next to an unrelated ablation just to save space.
- **Proximity**: Place figures and tables within **half a page** of their first text reference (early framing Figs. 1–2 may sit ahead). Reference **every** figure and table at least once in body text.
- **Secondary figures**: Share a row (two per row) or use `wrapfigure` when a single narrow visual fits beside prose.
- **Side-by-side symmetry**:
  - Center the gap between paired subfigures on the page — do not let wide Y-axis ticks push the pair right.
  - Align vertical centers of gravity, keep titles consistent (both titled or neither), and match caption first lines and line counts.
  See ready-to-use snippets in [figure_layout_snippets.tex](../templates/figure_layout_snippets.tex).

---

## 9. Variety, Rhythm, Tools & Vector Export

- **Mix figure types and table sizes naturally** (line plots, bars, heatmaps, qualitative samples, diagrams).
- **Interleave figures and tables** throughout the paper; avoid two consecutive text-only pages.
- **Always export plots and diagrams as vector PDF** (keep editable SVG/Python/HTML source alongside the PDF). Reserve PNG/JPG strictly for photos, generated samples, and previews.
- **Crop dead whitespace**: `bbox_inches='tight'` in Matplotlib, `pdfcrop` (TeX Live) for standalone PDFs.
- **Code-first HTML/CSS → Vector PDF**: Use `scripts/html_to_pdf.py` (Chrome/Edge `--print-to-pdf`). **Never** convert HTML → PNG → PDF.
- **Explore 3–4 layout options side by side** on one HTML page (start from [diagram_explorer.html](../templates/diagram_explorer.html)), pick the clearest, then polish.
- **Avoid text-to-image AI for structured diagrams** (arrows, alignment, equations, labels).
- **Overleaf–Dropbox sync** removes repetitive manual uploads during paper iteration.

---

## Attribution

Adapted from [zlab-princeton-internal/figure-guide](https://github.com/zlab-princeton-internal/figure-guide) (Zhuang Liu Lab @ Princeton University, CC BY 4.0) and synthesized with Kaiming He's visual methodology.
