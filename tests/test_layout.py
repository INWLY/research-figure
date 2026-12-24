"""Layout and LaTeX table integrity checks for research-figure."""
from decimal import Decimal
import io
from contextlib import redirect_stdout
from pathlib import Path
import re
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
skill = Path(__file__).resolve().parents[1] / ".agents/skills/research-figure"
sys.path.insert(0, str(skill / "scripts"))
import check_svg


class LayoutTests(unittest.TestCase):
    def test_placed_text(self):
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(io.StringIO()):
            svg = Path(tmp) / "chart.svg"
            svg.write_text('<svg viewBox="0 0 144 100"><text font-size="8">A</text>'
                           '<g transform="scale(2)"><text font-size="4">B</text></g></svg>')
            self.assertEqual(check_svg.measure(svg, 2), ([(8, "A")], 1))
            self.assertEqual(check_svg.main([str(svg), "--width", "1"]), 1)
            self.assertEqual(check_svg.main([str(svg), "--width", "2"]), 0)
            svg.write_text('<svg viewBox="0 0 144 100"><path d="M0 0"/></svg>')
            self.assertEqual(check_svg.main([str(svg), "--width", "2"]), 1)

    def test_table_deltas_match_displayed_rates(self):
        tex = (skill / "templates/results_delta_table.tex").read_text(encoding="utf-8")
        rows = [line.split("&") for line in tex.splitlines()
                if line.startswith("& ") and line.count("&") == 8 and "SR" not in line]
        self.assertEqual(len(rows), 8)
        for col in (3, 6):
            def number(cell):
                return Decimal(re.search(r"[+-]?\d+\.\d+", cell)[0])
            base = number(rows[0][col])
            ours = number(rows[-2][col])
            for row in rows:
                rate = number(row[col])
                for offset, ref in ((1, base), (2, ours)):
                    with self.subTest(row=row[1], col=col, offset=offset):
                        cell = row[col + offset]
                        delta = Decimal(0) if "--" in cell else number(cell)
                        self.assertEqual(delta, (rate - ref) * 100)

    def test_mae_comparison_table_rules(self):
        tex = (skill / "templates/mae_comparison_table.tex").read_text(encoding="utf-8")
        body = "\n".join(line for line in tex.splitlines() if not line.lstrip().startswith("%"))
        self.assertIn(r"\tablestyle", body)
        self.assertIn(r"\shline", body)
        self.assertNotIn("|", body)


if __name__ == "__main__":
    unittest.main(verbosity=2)
