# Drawing figures while writing

> **The Scanning Test:** A reader should grasp the paper's core claims and conclusions just by scanning the key figures, tables, and captions—at most glancing at captions, ideally without reading body text. See [figure-guide-rules.md](figure-guide-rules.md) for the complete canonical checklist.

## Find the material first

Look for the manuscript and its existing figure directory, the model definition, configuration, forward pass, loss, evaluation scripts, exported predictions and run tables. Inspect any supplied references or project `ref-figures/` visually. If the references are absent, use the patterns below. The package is self-contained. Learn the reading order, density, visual encoding and typography. Do not copy screenshots, paper-specific data, logos or decorative marks into the work.

For each planned visual, identify one reader question, the evidence file or section, what stays fixed, and the observation the reader should recover. Keep this brief internal. Reuse an existing figure if it already answers the question. Make figures during writing, so even the first substantive manuscript has the supporting visuals.

## Content essentials

- **Show concrete examples.** Include real dataset samples, environment screenshots, or model outputs so readers can immediately see what the data and results look like—especially for data-centric work.
- **Visual generation requires visual samples.** Never rely solely on numerical tables and plots for image/video/3D generation papers.
- **Use compact pseudocode for core algorithms.** A few lines of real PyTorch or clean pseudocode (MoCo / Wanda style) often explain the method faster than three paragraphs of prose (see [algorithm_pytorch.tex](../templates/algorithm_pytorch.tex)).

## Choose a composition by purpose

**Opening.** Show the discrepancy before showing the solution. Use one of these arrangements.

- **Aligned counterexample.** Use the same sample or token sequence twice. Align intermediate states. Mark only where the paths diverge and show the consequence at the same scale. State which outcomes are observed or merely conceptual.
- **Input, failure, intervention.** Place a concrete pair of inputs beside comparable outputs. Carry a crop, object outline, or time index across panels. Share the color scale. Add one quantitative inset if it establishes how often the example occurs.
- **Side-by-side old vs. new.** Contrast the legacy method and the proposed change left-to-right with concrete numbers or outcomes so the difference lands instantaneously (Wanda Fig. 1 pattern).
- **Phenomenon and prediction.** Pair a measured diagnostic with the distinguishing prediction or theoretical limit. Mark predictions, assumptions and held-out data distinctly. If no results exist, draw a conceptual contrast grounded in the supplied method. Avoid drawing hypothetical gains.

**Model.** First sketch the data path in words. Keep the **main method figure simple** (the key idea/steps only); push full multi-row pipelines to later figures or the appendix. For multiple branches, layer-wise injection, recurrence, multiscale blocks or separate training stages, follow [complex architectures](complex-architecture.md) and its named drawing primitives. Test the figure by following one input to its output and, separately, tracing each training loss back to the parameters it updates.

| Topology | Composition | What makes it readable |
|---|---|---|
| Encoder plus new operation | Overview across the page, enlarged operation underneath or to the right | Repeat the same symbol and accent at the two scales. Show the inside of the operation with a patch grid, weights, residuals or an equation. |
| Two modalities or views | Parallel aligned lanes, one visible fusion junction, then a shared trunk | Use real inputs when supplied. Match scales or token positions. Identify shared weights separately from shared features. |
| Pyramid or multiple scales | Fan out by resolution with identical operator alignment, converge at one explicit aggregation | Show receptive fields, tensor shapes and the actual merge operation. |
| Recurrent, diffusion or temporal | Unroll a few steps across a common time axis | Keep state, input, target and gradient paths on fixed tracks. Mark tied weights and omitted repetitions. |
| Teacher, frozen backbone or feedback | Put the inference path first and training-only paths on a second track | Distinguish gradient stops, parameter updates, and forward edges with a local key. Route return edges around the boundary. |
| Staged training | Align stages by the representations passed between them | Show which weights change, and which modules disappear at inference. |

Use the actual model's geometry. An image has spatial extent, a token sequence has order, feature channels have depth and a weight distribution has magnitude. Draw those objects. A chain of interchangeable boxes labeled with module names rarely explains the method. Use boxes for operators and a different mark for states. Keep an uninterrupted primary path, ports aligned, arrowheads in open space and fan-in operations explicit. Avoid decorative arrows, repeated headings, gratuitous shadows and ambiguous crossings. Leave room for labels before placing weights or thumbnails.

**Experiments.** Read the companion [**`research-taste`**](https://github.com/INWLY/research-taste) skill's `references/data-analysis.md` (and `paired_runs.py`) before comparing raw runs. Pair a controlled comparison with the most informative boundary, ablation or failure. Use a common axis for like quantities. Plot independent points or repeat uncertainty where available. For qualitative evaluation use identical IDs, crop, transform, zoom and color normalization across methods. Record the selection rule and include an adverse example. For representations use the same fitted projection and sample set for comparable plots. Attention maps, masks and reconstructions require actual corresponding arrays. If only aggregates exist, plot the reported points without inventing run-level marks, fits or error bars.

## Drawing toolkit & layout exploration

Create a project-specific script using this skill's `scripts/` directory on the Python import path. Inspect a render of the closest layout before adapting it.

- **Code-first vector workflows**: Python (Matplotlib / SVG) and **HTML/CSS → Chrome Print-to-PDF** are preferred over PowerPoint/Keynote for iterative precision. Keep source files next to the PDF. Use `scripts/html_to_pdf.py` to produce true vector PDFs (+ optional `pdfcrop`). **Never** convert HTML → PNG → PDF (it rasterizes text and blurs on zoom).
- **Explore 3–4 layouts at once**: Start from [diagram_explorer.html](../templates/diagram_explorer.html) to compare 3–4 layout candidates side by side on one HTML page (minimal core flow, old-vs-new, Vero soft bg, DyT dark bg), pick the clearest composition, and then polish it.
- **Avoid text-to-image AI for diagrams**: Diffusion/image models struggle with exact arrows, alignments, labels, and equations; draw structure programmatically and reserve image generators only for isolated organic illustrations or photos when needed.

```sh
uv run --with matplotlib --with numpy scripts/paper_example.py --outdir previews/study
```

- [Paper example](../scripts/paper_example.py) renders a paired image diagnostic, a model with a shared offset, and an experiment with a counterexample. It also creates Markdown and LaTeX drafts with relative paths and a CSV. Adapt the layout and writing pattern. Keep its simulations out of user work.
- [PaperCanvas](../scripts/paper_canvas.py) uses a top-left origin in physical points. At 72 pt per inch, 495 pt spans 6.875 inches. Use 234 pt for 3.25 inches. Draw at final size. Place inputs with `image()`, `tokens()`, `stack()` or `matrix()`. Connect `block()` or `junction()` objects via `.e`, `.west`, `.n`, `.s` or `.port("w", fraction)`. Pass explicit waypoints to `arrow()` for residuals and branches. Add real Matplotlib axes via `plot()`. Label with `limit=` to constrain line widths. `save()` preflights canvas labels and plot bounds, then writes PDF, SVG and PNG. Check edges and all plot annotations visually.

## Captions

- **Detailed captions for key figures and tables.** Never leave a core result with a half-line stub caption. Lead with the main takeaway, define marks/colors/error bars, and state the essential experimental setting.
- **Smaller than body text**: Set `\captionsetup{font=footnotesize}` (or at least `font=small`, matching venue rules) so captions separate cleanly from prose on a quick scan.
- **Placement & spacing**: Put captions **below** both figures and tables by default (unless the venue dictates otherwise). Manually check and adjust the vertical gap between visual, caption, and surrounding prose.
- **Zero typos**: Re-read every caption after final edits.

## Page layout, alignment & rhythm

- **Full width for key figures.** One row should convey one concept. Do not squeeze a hero figure next to an unrelated ablation just to save space; make a companion subfigure or let it span the width.
- **Proximity**: Place figures/tables within **half a page** of their first text reference (early framing Figs. 1–2 may sit ahead). Reference **every** figure and table at least once in the body text.
- **Secondary figures**: Less critical ablations or side analyses can share a row (two per row). Use `wrapfigure` only when a single narrow visual naturally embeds alongside prose.
- **Symmetry for side-by-side figures**: Keep the gap centered on the page—do not let wide y-axis ticks push the pair rightward. Visually align the vertical center of gravity (titles, labels, plot boxes), keep structural symmetry (both titled or neither), and match caption first lines and line counts. Ready-to-use LaTeX snippets live in [figure_layout_snippets.tex](../templates/figure_layout_snippets.tex).
- **Variety & rhythm**: Mix line plots, bars, heatmaps, qualitative samples, diagrams, and varied table sizes naturally. **Interleave figures and tables** throughout the paper rather than clustering them all on separate pages. Avoid two consecutive pages with no figure or table (and keep even one text-only page rare).

## Build and integrate

- Start from [paper_canvas.py](../scripts/paper_canvas.py) for a fresh, physical-size composition. Read its short API and adapt the [worked example](../scripts/paper_example.py) as code. The example runs its own toy experiment. Never use its outputs or thresholds in a real paper. Use [the existing kits](visuals-and-tables.md) for additional operators or plots.
- Save a project-specific build script alongside the manuscript. Make its inputs and rerun command clear. Use relative paths for the manuscript assets. Export **vector PDF** for LaTeX, **SVG** for editing, and **PNG** for preview. Keep the same semantic colors, type and line weights across figures. Pick the actual column width and fonts, including CJK glyphs for Chinese. For crowded figures, separate the detailed view or span two columns.
- For LaTeX use `graphicx`, a `figure` or `figure*` as appropriate, a width relative to the enclosing line, a caption then a unique label and a prose reference. For Markdown embed the preview with descriptive alt text, a nearby caption and an explicit prose callout. Deliver actual assets with source even if the user did not ask for filenames.
- Render at final width. Inspect via an image or PDF viewer at 100% zoom. Trace arrows, visually check for collisions, clipping and small type, validate important numbers and examine the page around each float. Check that the paragraph, caption and marks assert the same thing. Fix and rerender before delivery. Record missing checks if a renderer is unavailable.
- When blocked on data, produce whatever the known facts support. State exactly which file, mapping or assumption is missing for the rest. No invented measurements, decorative fake heatmaps, broken image links or empty placeholders.
