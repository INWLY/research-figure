"""Tests for zlab figure-guide defaults, templates, and automated audits."""
import io
import os
import re
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.dont_write_bytecode = True
os.environ["MPLBACKEND"] = "Agg"

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".agents/skills/research-figure"
sys.path.insert(0, str(SKILL / "scripts"))

import matplotlib.pyplot as plt
import numpy as np

from architecture import Architecture
import check_latex_table
import check_svg
import html_to_pdf
import kaiming_plot_kit as kit


class FigureGuideTests(unittest.TestCase):
    def tearDown(self):
        plt.close("all")

    def test_architecture_defaults_to_sans_serif(self):
        c_default = Architecture(234, 90)
        self.assertFalse(any("Times" in f or "Serif" in f for f in c_default.fonts))
        c_serif = Architecture(234, 90, serif=True)
        # Opt-in serif mode should still run and preserve at least one font
        self.assertTrue(len(c_serif.fonts) >= 1)

    def test_check_svg_figure_guide_passes_refactored_template(self):
        svg_path = SKILL / "templates/conceptual_side_by_side.svg"
        issues = check_svg.audit_figure_guide(svg_path, width=6.875, caption_pt=8.0)
        self.assertEqual(issues, [], f"Unexpected issues: {issues}")
        with redirect_stdout(io.StringIO()):
            rc = check_svg.main([str(svg_path), "--width", "6.875", "--caption-pt", "8", "--figure-guide"])
        self.assertEqual(rc, 0)

    def test_check_svg_figure_guide_flags_ai_slop(self):
        slop = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 180" font-family="Times New Roman, serif">
          <defs><filter id="sh"><feDropShadow dx="0" dy="2" stdDeviation="2"/></filter></defs>
          <rect x="10" y="10" width="120" height="50" fill="#fff" stroke="#9ca3af" filter="url(#sh)"/>
          <text x="20" y="30" font-size="8" font-weight="bold" fill="#6b7280">INPUT</text>
          <text x="20" y="45" font-size="8" font-weight="bold" fill="#6b7280">ENCODER</text>
          <text x="150" y="30" font-size="8" font-weight="bold" fill="#6b7280">STUDENT</text>
          <text x="150" y="45" font-size="8" font-weight="bold" fill="#6b7280">OBJECTIVE</text>
        </svg>"""
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "slop.svg"
            p.write_text(slop, encoding="utf-8")
            issues = check_svg.audit_figure_guide(p, width=3.25, caption_pt=8.0)
            joined = "\n".join(issues)
            self.assertIn("below", joined)
            self.assertIn("Serif", joined)
            self.assertIn("Drop shadow", joined)
            self.assertIn("ALL-CAPS", joined)
            self.assertIn("bolding", joined)
            self.assertIn("gray", joined)

    def test_latex_table_linter_bad_vs_good(self):
        good_tex = (SKILL / "templates/mae_comparison_table.tex").read_text(encoding="utf-8")
        self.assertEqual(check_latex_table.lint_latex_table(good_tex), [])

        bad_tex = r"""
        \begin{table}[t]
        \caption{Bad table above tabular.}
        \renewcommand{\arraystretch}{0.8}
        \begin{tabular}{|l|l|l|}
        \hline
        \textbf{Method} & \textbf{Acc} & \textbf{Params} \\
        \hline
        ResNet & 76.13 & 25.6 \\
        \textbf{Ours} & \textbf{83.1} & \textbf{28.4} \\
        \hline
        \end{tabular}
        \end{table}
        """
        issues = "\n".join(check_latex_table.lint_latex_table(bad_tex))
        self.assertIn("Vertical rule", issues)
        self.assertIn("arraystretch", issues)
        self.assertIn("Caption appears above", issues)
        self.assertIn("Header row", issues)
        self.assertIn("bolds all", issues)
        self.assertIn("decimal precisions", issues)

    def test_zlab_plot_template_and_validator(self):
        kit.apply_zlab_style(base_font_size=8.5)
        fig, ax = plt.subplots(figsize=(3.25, 2.1))
        kit.plot_zlab_template(
            ax,
            [1, 2, 4, 8, 16, 32],
            [
                {"name": "Ours", "y": [62.0, 68.5, 73.8, 77.6, 80.1, 81.4]},
                {"name": "Baseline", "y": [55.2, 60.1, 65.0, 69.3, 73.0, 75.8]},
            ],
            xlabel="Training Compute (GPU days)",
            ylabel="Top-1 Accuracy (%)",
            title="ImageNet-1K",
            yticks=[55, 60, 65, 70, 75, 80],
        )
        self.assertEqual(kit.validate_zlab_plot(fig, ax, plot_kind="line"), [])

        # Bad plot: portrait ratio, ugly non-round ticks, serif font, red-green heatmap
        kit.apply_paper_serif_style()
        fig_bad, ax_bad = plt.subplots(figsize=(2.0, 3.5))
        ax_bad.imshow(np.arange(16).reshape(4, 4), cmap="RdYlGn")
        ax_bad.set_yticks([30.3, 71.1, 96.9])
        issues = "\n".join(kit.validate_zlab_plot(fig_bad, ax_bad, plot_kind="line"))
        self.assertIn("not landscape", issues)
        self.assertIn("non-round", issues)
        self.assertIn("font.family", issues)
        self.assertIn("red-green", issues)

    def test_set_round_yticks_auto(self):
        fig, ax = plt.subplots(figsize=(3.25, 2.1))
        ax.set_ylim(29.3, 81.7)
        ticks = kit.set_round_yticks(ax)
        self.assertGreaterEqual(len(ticks), 4)
        self.assertEqual(ticks[0] % 10, 0)
        self.assertEqual(ticks[-1] % 10, 0)

    def test_html_to_pdf_dry_run(self):
        html = SKILL / "templates/diagram_explorer.html"
        with tempfile.TemporaryDirectory() as tmp:
            pdf = Path(tmp) / "explorer.pdf"
            cmds = html_to_pdf.convert_html_to_pdf(html, pdf, dry_run=True)
            self.assertGreaterEqual(len(cmds), 1)
            self.assertIn("--print-to-pdf=", " ".join(cmds[0]))
            self.assertIn("--headless", cmds[0])

    def test_tsne_umap_demo_high_density_sans_serif(self):
        fig = kit.plot_exp_tsne_umap_demo()
        self.assertEqual(len(fig.axes), 5)  # 4 panels + 1 colorbar
        fam = plt.rcParams.get("font.family", ["sans-serif"])
        fam_str = " ".join(fam) if isinstance(fam, (list, tuple)) else str(fam)
        self.assertIn("sans", fam_str.lower())

    def test_data_gallery_demo_speedup_and_sans_serif(self):
        fig = kit.plot_data_gallery_demo()
        self.assertGreaterEqual(len(fig.axes), 5)
        self.assertEqual(len(fig.axes[0].child_axes), 1)
        fam = plt.rcParams.get("font.family", ["sans-serif"])
        fam_str = " ".join(fam) if isinstance(fam, (list, tuple)) else str(fam)
        self.assertIn("sans", fam_str.lower())

        ax_b = fig.axes[1]
        x_ours, y_ours = ax_b.lines[0].get_xdata(), ax_b.lines[0].get_ydata()
        x_peer, y_peer = ax_b.lines[1].get_xdata(), ax_b.lines[1].get_ydata()
        y_target = float(y_peer[-1])
        expected_ratio = float(x_peer[-1]) / float(10.0 ** np.interp(y_target, y_ours, np.log10(x_ours)))
        matches = re.findall(r"([\d.]+)× less FLOPs at 85\.5%", " ".join(t.get_text() for t in ax_b.texts))
        self.assertEqual(len(matches), 1)
        self.assertAlmostEqual(float(matches[0]), expected_ratio, delta=0.1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
