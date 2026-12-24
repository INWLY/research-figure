#!/usr/bin/env python3
"""Export HTML/CSS/SVG diagrams directly to TRUE vector PDF via headless Chrome/Edge.

Never convert HTML -> PNG -> PDF (that rasterizes text and blurs on zoom).
Optionally runs `pdfcrop` (TeX Live) when available to strip dead whitespace.
Python 3.9+ stdlib only.
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path
from typing import List, Optional

CANDIDATE_BROWSERS = (
    "google-chrome",
    "chromium",
    "chromium-browser",
    "chrome",
    "msedge",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
)


def find_browser() -> Optional[str]:
    for cand in CANDIDATE_BROWSERS:
        found = shutil.which(cand)
        if found:
            return found
        if Path(cand).is_file():
            return cand
    return None


def build_print_command(html_path: Path, pdf_path: Path, browser: Optional[str] = None) -> List[str]:
    exe = browser or find_browser() or "chrome"
    uri = html_path.resolve().as_uri()
    return [
        exe,
        "--headless",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path.resolve()}",
        uri,
    ]


def convert_html_to_pdf(
    html_path: Path,
    pdf_path: Path,
    *,
    crop: bool = True,
    dry_run: bool = False,
) -> List[List[str]]:
    if not html_path.is_file():
        raise FileNotFoundError(f"HTML file not found: {html_path}")
    browser = find_browser()
    if browser is None and not dry_run:
        raise RuntimeError(
            "No Chrome/Chromium/Edge executable found. Install Chrome or print manually via Chrome Print-to-PDF."
        )
    cmds: List[List[str]] = [build_print_command(html_path, pdf_path, browser=browser)]
    pdfcrop = shutil.which("pdfcrop")
    if crop and (pdfcrop or dry_run):
        cmds.append([pdfcrop or "pdfcrop", str(pdf_path.resolve()), str(pdf_path.resolve())])
    if dry_run:
        return cmds
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    for cmd in cmds:
        subprocess.run(cmd, check=True)
    return cmds


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path, help="Input HTML/SVG page.")
    parser.add_argument("-o", "--output", type=Path, required=True, help="Output vector PDF path.")
    parser.add_argument("--no-crop", action="store_true", help="Skip pdfcrop even if installed.")
    parser.add_argument("--dry-run", action="store_true", help="Print the exact commands without executing.")
    args = parser.parse_args(argv)
    try:
        cmds = convert_html_to_pdf(args.html, args.output, crop=not args.no_crop, dry_run=args.dry_run)
    except (FileNotFoundError, RuntimeError, subprocess.CalledProcessError) as err:
        print(f"Error: {err}")
        return 1
    for cmd in cmds:
        print(" ".join(cmd))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
