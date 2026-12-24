"""Screen SVG text sizes and optionally audit figure-guide standards. Python 3.9+."""
import argparse
import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path


def _parse_hex_luminance(color_str):
    """Return relative luminance [0, 1] for simple hex colors, or None."""
    m = re.fullmatch(r"#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})", (color_str or "").strip())
    if not m:
        return None
    hx = m.group(1)
    if len(hx) == 3:
        hx = "".join(c * 2 for c in hx)
    r, g, b = (int(hx[i:i + 2], 16) / 255.0 for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def _style_prop(node, prop):
    style = node.get("style", "")
    m = re.search(rf"(?:^|;)\s*{re.escape(prop)}:\s*([^;]+)", style)
    if m:
        return m.group(1).strip()
    return (node.get(prop) or "").strip()


def measure(path, width):
    """Return (pt, sample) pairs and a count of unsupported text runs."""
    root = ET.parse(path).getroot()
    box = re.split(r"[,\s]+", root.get("viewBox", "").strip())
    if len(box) != 4 or not 0 < float(box[2]) < math.inf:
        raise ValueError("Expected an SVG with a positive viewBox width")
    factor = width * 72 / float(box[2])
    sizes, skipped = [], []

    def visit(node, scaled=False):
        transform = node.get("transform", "")
        style = node.get("style", "")
        scaled = scaled or bool(re.search(r"(?:scale|matrix|skewX|skewY)\s*\(", transform)
                                or "transform:" in style)
        if node.tag.split("}")[-1] in ("text", "tspan") and (node.text or "").strip():
            size = _style_prop(node, "font-size")
            match = re.fullmatch(r"(\d+(?:\.\d+)?)(?:px)?", size)
            if match and not scaled:
                sizes.append((float(match[1]) * factor, node.text.strip()))
            else:
                skipped.append(node)
        for child in node:
            visit(child, scaled)

    visit(root)
    return sizes, len(skipped)


def audit_figure_guide(
    path,
    width,
    *,
    caption_pt=8.0,
    allow_serif=False,
    check_diagram=True,
):
    """Audit an SVG against zlab figure-guide rules.

    Returns a list of issue strings (empty list means clean).
    """
    issues = []
    root = ET.parse(path).getroot()
    sizes, _ = measure(path, width)
    min_allowed = 0.80 * caption_pt
    if not sizes:
        issues.append("No measurable text found in SVG.")
    else:
        tiny = [(pt, txt) for pt, txt in sizes if pt < min_allowed]
        if tiny:
            smallest, sample = min(tiny)
            issues.append(
                f"{len(tiny)}/{len(sizes)} text run(s) below {min_allowed:.2f} pt "
                f"(80% of {caption_pt:g} pt caption); smallest {smallest:.2f} pt ({sample[:32]!r})."
            )

    text_labels = []
    bold_count = 0
    caps_count = 0
    ink_luminances = []
    serif_families = []
    has_drop_shadow = False

    def walk(node, inherited_family="", inherited_weight="", inherited_fill=""):
        nonlocal bold_count, caps_count, has_drop_shadow
        tag = node.tag.split("}")[-1]
        if tag == "feDropShadow":
            has_drop_shadow = True
        family = _style_prop(node, "font-family") or inherited_family
        weight = _style_prop(node, "font-weight") or inherited_weight
        fill = _style_prop(node, "fill") or inherited_fill
        stroke = _style_prop(node, "stroke")
        if tag in ("rect", "line", "path", "polygon", "circle"):
            for col in (stroke, fill):
                if col and col.lower() not in ("none", "white", "#fff", "#ffffff"):
                    lum = _parse_hex_luminance(col)
                    if lum is not None:
                        ink_luminances.append(lum)
        if tag in ("text", "tspan") and (node.text or "").strip():
            txt = node.text.strip()
            text_labels.append(txt)
            if family and not allow_serif:
                low_fam = family.lower()
                # Check if primary font is serif (ignoring generic fallback after sans-serif)
                first_font = low_fam.split(",")[0].strip().strip("'\"")
                if any(s in first_font for s in ("times", "georgia", "palatino", "garamond")) or first_font == "serif":
                    serif_families.append(family)
            if weight.lower() in ("bold", "700", "800", "900"):
                bold_count += 1
            letters = re.sub(r"[^A-Za-z]", "", txt)
            if len(letters) >= 4 and letters.isupper():
                caps_count += 1
            if fill and fill.lower() not in ("none", "white", "#fff", "#ffffff"):
                lum = _parse_hex_luminance(fill)
                if lum is not None:
                    ink_luminances.append(lum)
        for child in node:
            walk(child, family, weight, fill)

    walk(root)

    if serif_families and not allow_serif:
        issues.append(
            f"Serif primary font detected ({serif_families[0]!r}); figure-guide recommends Arial/Helvetica sans-serif."
        )
    if check_diagram:
        if has_drop_shadow:
            issues.append(
                "Drop shadow (<feDropShadow>) detected; avoid web-card shadows in academic diagrams."
            )
        if len(text_labels) >= 4 and caps_count / len(text_labels) >= 0.4:
            issues.append(
                f"Pervasive ALL-CAPS labels ({caps_count}/{len(text_labels)}); use sentence case."
            )
        if len(text_labels) >= 4 and bold_count / len(text_labels) >= 0.5:
            issues.append(
                f"Pervasive bolding ({bold_count}/{len(text_labels)} labels bold); avoid bolding entire categories."
            )
        if ink_luminances and min(ink_luminances) > 0.25:
            issues.append(
                f"Darkest ink luminance is {min(ink_luminances):.2f} (gray); default diagram text/borders/arrows to pure black."
            )
    return issues


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("svg", nargs="+", type=Path)
    parser.add_argument("--width", type=float, required=True, help="Placed width in inches")
    parser.add_argument("--min-pt", type=float, default=6.5)
    parser.add_argument("--figure-guide", action="store_true",
                        help="Enable full zlab figure-guide audit (sans-serif, pure-black ink, anti-AI-slop).")
    parser.add_argument("--caption-pt", type=float, default=8.0,
                        help="Target caption font size in pt when --figure-guide is set.")
    parser.add_argument("--allow-serif", action="store_true",
                        help="Allow serif fonts (e.g., deliberately math-heavy figures).")
    args = parser.parse_args(argv)
    if not all(0 < v < math.inf for v in (args.width, args.min_pt, args.caption_pt)):
        parser.error("Width and minimum/caption sizes must be positive and finite")
    print("Screening explicit text only. Inspect paths, CSS, skipped text and overlaps visually.")
    failed = False
    for path in args.svg:
        try:
            sizes, skipped = measure(path, args.width)
            if not sizes:
                raise ValueError("No measurable text")
        except (ET.ParseError, ValueError, OSError) as err:
            print(f"{path.name}: {err}")
            failed = True
            continue
        smallest, label = min(sizes)
        below = sum(size < args.min_pt for size, _ in sizes)
        print(f"{path.name}: {below}/{len(sizes)} below {args.min_pt:g} pt, "
              f"min {smallest:.2f} pt ({label[:40]!r}), {skipped} skipped.")
        if below:
            failed = True
            if smallest > 0:
                required = math.ceil(100 * args.width * args.min_pt / smallest) / 100
                print(f"Reflow or use at least {required:.2f} inches for measured labels.")
        if args.figure_guide:
            fg_issues = audit_figure_guide(
                path, args.width, caption_pt=args.caption_pt, allow_serif=args.allow_serif
            )
            if fg_issues:
                failed = True
                for issue in fg_issues:
                    print(f"  [figure-guide] {issue}")
            else:
                print(f"  [figure-guide] PASS (caption={args.caption_pt:g} pt)")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
