#!/usr/bin/env python3
"""Lint LaTeX tables against Zhuang Liu Lab's figure-guide standards. Python 3.9+ stdlib."""
from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import List


def _strip_comments(tex: str) -> str:
    lines = []
    for line in tex.splitlines():
        # Remove unescaped % comments
        cleaned = re.sub(r"(?<!\\)%.*$", "", line)
        lines.append(cleaned)
    return "\n".join(lines)


def _split_cells(row: str) -> List[str]:
    return [c.strip() for c in re.split(r"(?<!\\)&", row)]


def _is_numeric_cell(cell: str) -> bool:
    plain = re.sub(r"\\textbf\{([^}]*)\}", r"\1", cell)
    plain = plain.replace("$", "").replace("%", "").strip()
    return bool(re.fullmatch(r"[+-]?\d+(?:\.\d+)?", plain))


def _decimal_places(cell: str) -> int | None:
    plain = re.sub(r"\\textbf\{([^}]*)\}", r"\1", cell)
    m = re.search(r"[+-]?\d+(?:\.(\d+))?", plain)
    if not m:
        return None
    return len(m.group(1) or "")


def lint_latex_table(tex: str) -> List[str]:
    """Return a list of figure-guide LaTeX table issues (empty means clean)."""
    body = _strip_comments(tex)
    issues: List[str] = []

    # 1) Vertical rules in tabular spec
    for m in re.finditer(r"\\begin\{tabular\}(?:\[[^\]]*\])?\{([^}]*)\}", body):
        spec = m.group(1)
        if "|" in spec:
            issues.append(f"Vertical rule '|' found in tabular spec {{{spec}}}; remove all vertical lines.")

    # 2) Squeezed \arraystretch < 1.0
    for m in re.finditer(r"\\renewcommand\{\\arraystretch\}\{([0-9.]+)\}", body):
        val = float(m.group(1))
        if val < 1.0:
            issues.append(f"Tight row spacing \\arraystretch{{{val}}}; use >= 1.0 (e.g., \\tablestyle{{4pt}}{{1.1}}).")

    # 3) Caption placed above tabular instead of below
    cap_match = re.search(r"\\caption(?:of\{table\})?\{", body)
    tab_start = re.search(r"\\begin\{tabular\}", body)
    tab_end = re.search(r"\\end\{tabular\}", body)
    if cap_match and tab_start and tab_end and cap_match.start() < tab_start.start():
        issues.append("Caption appears above \\begin{tabular}; figure-guide places table captions below by default.")

    # 4) Analyze rows inside tabular blocks
    for tm in re.finditer(r"\\begin\{tabular\}(?:\[[^\]]*\])?\{[^}]*\}(.*?)\\end\{tabular\}", body, flags=re.S):
        inner = tm.group(1)
        raw_rows = re.split(r"\\\\", inner)
        data_rows: List[List[str]] = []
        header_seen = False
        for rr in raw_rows:
            r = re.sub(r"\\(?:hline|shline|toprule|midrule|bottomrule|cmidrule(?:\([^)]*\))?\{[^}]*\})", "", rr).strip()
            if not r or "&" not in r:
                continue
            cells = _split_cells(r)
            if not header_seen:
                header_seen = True
                if any(r"\textbf{" in c for c in cells):
                    issues.append("Header row uses \\textbf; do not bold table headers.")
                continue
            data_rows.append(cells)

        # Check whole-row bolding on numeric cells
        for row_idx, cells in enumerate(data_rows, start=1):
            num_cells = [c for c in cells[1:] if _is_numeric_cell(c)]
            if len(num_cells) >= 2 and all(r"\textbf{" in c for c in num_cells):
                issues.append(
                    f"Data row {row_idx} ({cells[0]}) bolds all {len(num_cells)} numeric cells; bold only the best value per column."
                )

        # Check consistent decimal precision per numeric column
        if data_rows:
            ncols = max(len(r) for r in data_rows)
            for col in range(1, ncols):
                decs = set()
                for cells in data_rows:
                    if col < len(cells) and _is_numeric_cell(cells[col]):
                        dp = _decimal_places(cells[col])
                        if dp is not None:
                            decs.add(dp)
                if len(decs) > 1:
                    issues.append(
                        f"Column {col + 1} mixes decimal precisions {sorted(decs)}; format numeric columns consistently."
                    )
    return issues


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tex", nargs="+", type=Path, help="LaTeX table file(s) to lint.")
    args = parser.parse_args(argv)
    failed = False
    for path in args.tex:
        try:
            content = path.read_text(encoding="utf-8")
        except OSError as err:
            print(f"{path.name}: {err}")
            failed = True
            continue
        issues = lint_latex_table(content)
        if issues:
            failed = True
            print(f"{path.name}: {len(issues)} issue(s)")
            for issue in issues:
                print(f"  [figure-guide] {issue}")
        else:
            print(f"{path.name}: PASS (zero vertical lines, clean spacing & decimals)")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
