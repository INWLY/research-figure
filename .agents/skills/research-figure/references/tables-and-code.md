# LaTeX Tables & PyTorch Pseudocode

Use this guide when formatting comparison tables, multi-subtable ablations, delta tables, or compact algorithm blocks.

## 1. Table standards (zero vertical lines)

- **Remove every vertical rule (`|`)**—never write `\begin{tabular}{|l|l|}`.
- **Spacing & column alignment:** Use MAE macros (`\tablestyle{4pt}{1.1}`, `\shline`, `x{w}` fixed-width centered numeric columns) or `booktabs` (`\aboverulesep=0pt`, `\belowrulesep=0pt`, `\extrarowheight=1.5pt` when pairing with `\rowcolor`). Center headers above equal-width numeric columns.
- **Selective bolding:** Bold **only** the best value in each column—never bold whole rows or header rows.
- **Consistency:** Sentence-case headers, uniform decimal precision within each numeric column, caption **below** the table, and lead with the takeaway.
- **Honesty:** Replace all demo values and intervals with checked numbers or explicit `XX.X` placeholders.

## 2. Templates (`templates/`)

- **[mae_comparison_table.tex](../templates/mae_comparison_table.tex)** — Single-column comparison table using `\tablestyle`, `\shline`, and `x{w}` centered columns.
- **[ablation_subtable.tex](../templates/ablation_subtable.tex)** — Compact `booktabs` + `subcaption` + `colortbl` grid with gray-highlighted default anchor rows (load `colortbl` instead of `[table]{xcolor}` if conference template already loads `xcolor`).
- **[results_delta_table.tex](../templates/results_delta_table.tex)** — Color-coded delta table (`\poscell` blue / `\negcell` rose, inline 95% CI, rotated group headers).
- **[algorithm_pytorch.tex](../templates/algorithm_pytorch.tex)** — ~15-line PyTorch-style pseudocode (`escapeinside={(*@}{@*)}` + `\codehl{...}` to highlight 1–3 pivotal lines; escape underscores as `\_` inside `\codehl`). Verify tensor dimensions through every op, especially batch size 1.

## 3. Automated lint

Run after editing any table `.tex` file:

```sh
python scripts/check_latex_table.py path/to/table.tex
```

Checks for vertical rules (`|`), cramped `arraystretch`, bold headers/whole rows, caption placed above `tabular`, and mixed decimal precisions. Fix all reported issues before placing into the manuscript.
