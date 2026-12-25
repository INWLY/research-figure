# Method Diagrams & Complex Architectures

Use this guide for conceptual Fig. 1 comparisons, side-by-side diagrams, and multi-branch, multiscale, or feedback architectures.

## 1. Diagram craft & anti-AI-HTML-slop

- **Core idea first:** Keep main Fig. 1 simple (decisive mechanism only); move full component-by-component pipelines to later figures or the appendix. Side-by-side old-vs-new with concrete numbers/shapes lands fastest.
- **Ink & geometry:** Default text, thin borders, and borderless sharp arrows to pure black (`#000000` / `#111827`). Gray is strictly secondary and never the darkest ink. Size boxes snugly around text; keep arrows short and proportional to box gaps.
- **Clean alternatives:** Replace excess divider lines with soft tinted blocks separated by white gaps (*Vero* style), or compact dark boxes with white text (*DyT* style). Close large prompt/text boxes on all four sides.
- **Never emit AI-HTML slop** (caught by `check_svg.py --figure-guide`): pervasive `ALL-CAPS` labels, pervasive bolding, gray curved arrows/dividers/faded text, drop shadows, 3D bevels, or glassmorphism gradients.
- **Explore layouts via code:** Compare 3–4 options side by side in [diagram_explorer.html](../templates/diagram_explorer.html), then export **true vector PDF** with `python scripts/html_to_pdf.py diagram.html -o diagram.pdf` (never HTML → PNG → PDF). Avoid text-to-image AI for structured diagrams.

## 2. Complex architecture topologies

Start from the model's forward method, configs, shapes, and loss. List **indispensable edges** (layer taps, skip bypasses, shared vs. frozen weights, training-only losses, iteration indices) and leave unknown dimensions symbolic. Draw at **two scales** (overview + zoomed novel operation using matching symbols and colors).

| Topology | Readable composition |
|---|---|
| Encoder + new op | Overview across page; zoom inside op underneath/beside with matching symbol |
| Two modalities / views | Parallel aligned lanes → one visible fusion junction → shared trunk (mark shared weights vs. features) |
| Pyramid / multiscale | Fan out by resolution with aligned ops → converge at explicit merge with shapes |
| Recurrent / diffusion / temporal | Unroll a few steps along one time axis; fixed tracks for state/input/target/grad |
| Teacher / frozen / feedback | Inference path first, training-only path on second track; route return edges outside |
| Staged training | Align stages by passed representations; mark trainable vs. inference-dropped modules |

Use real geometry (spatial extent, token order, channel depth) instead of generic module-name boxes. Mark forward flow, gradient stops, and parameter updates with a local key.

## 3. Building with `scripts/architecture.py`

Default preset: Arial/Helvetica sans-serif (`serif=False`), flat matte boxes (`depth=False`, `bold=False`), tokens `STEEL` (`#6E8DB4`), `STEEL_LIGHT`, `STEEL_PALE`, `SAND` (`#EFE1C6`), `SAGE_TINT`, `BURGUNDY` (`#8B1E29`), `SLATE_EDGE` (`#1F2937`).

```python
from architecture import Architecture, STEEL, SAND
c = Architecture(234, 84)
c.layer("x", 5, 37, 45, 21, "Input", STEEL, shape=("T", "d"))
c.layer("f", 76, 37, 51, 21, "Filter", SAND, shape=("T", "d"))
c.merge("add", 157, 47.5, "+", shape=("T", "d"))
c.link("x", "f")
c.link("f", "add")
c.link("x", "add", "nn", via=((27.5, 16), (157, 16)), color=STEEL)
c.layer("y", 182, 37, 47, 21, "Output", STEEL)
c.link("add", "y")
c.require(("x", "add"), ("f", "add"), ("add", "y"))
c.save("figures/residual", placed_width=3.25)
```

- `link(src, dst, "es", at=(.25,.75), curve=True, via=..., kind="feedback"|"training", stop_gradient=True, stop_at=.3)`; register composites with `region`, `chips`, `planes`, `spark`, or `register()`.
- `save()` exports PDF, SVG, PNG, and a JSON edge inventory; checks block overlaps, line-through-label collisions, incomplete merges, and shape mismatches at `+`/`⊙`. Audit the JSON inventory against the forward pass.
- Screen placed-width typography and anti-slop rules:
  ```sh
  python scripts/check_svg.py path/to/fig.svg --width 3.25 --caption-pt 8 --figure-guide
  ```
  Math subscripts typically need `9.5–10 pt` source size to clear a `6.5 pt` floor. Always rasterize (`resvg-py` or Chrome) and inspect at 100% zoom.

## 4. Executable layouts & other templates

- **`scripts/layered_grounding.py --config model.json --outdir figures`** (only for matching dual-stream gated cross-attention; keys: `vision_ends`, `language_ends`, `prompt`, `bands`, `images`, `grid`, `freeze_vision`, `freeze_language`; `--demo` for synthetic preview).
- **`scripts/temporal_pyramid.py --outdir preview`** (synthetic dilated pyramid + softmax gates; replace computation and data marks together for real work).
- Also available: `scripts/kaiming_diagram_kit.py` (SVG pipelines/tensor grids), `scripts/paper_arch_kit.py` (`LOOPMAX_BOX_STYLES`, opt-in serif math), [conceptual_side_by_side.svg](../templates/conceptual_side_by_side.svg), and [tikz_diagram.tex](../templates/tikz_diagram.tex).
