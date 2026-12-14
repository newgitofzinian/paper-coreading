#!/usr/bin/env python3
"""Render a designed method-flow diagram from JSON using Pillow."""
import argparse
import json
import os
from functools import lru_cache
from math import atan2, cos, pi, sin
from pathlib import Path
from tempfile import NamedTemporaryFile

from PIL import Image, ImageDraw, ImageFont

BACKGROUND = "#f8fbf8"
INK = "#172f2c"
MUTED = "#48615d"
TASK = "#395f9a"
REVIEW = "#a85c2f"
PALETTES = {
    "mint": ("#def1e6", "#8cbaa4"),
    "review": ("#fff1dd", "#c6a16a"),
    "data": ("#e8eff9", "#93a8c5"),
    "plain": ("#ffffff", "#aabbba"),
    "strong": ("#cce9d9", "#79ae95"),
}


def arrow_points(points, curve):
    if not curve:
        return points
    start, control_one, control_two, end = points
    result = []
    for i in range(51):
        t = i / 50
        u = 1 - t
        result.append([
            round(u**3 * a + 3 * u**2 * t * b + 3 * u * t**2 * c + t**3 * d)
            for a, b, c, d in zip(start, control_one, control_two, end)
        ])
    return result


def render(spec, regular_font, bold_font):
    im = Image.new("RGB", tuple(spec["size"]), BACKGROUND)
    draw = ImageDraw.Draw(im)

    @lru_cache(maxsize=None)
    def font(size, bold=False):
        return ImageFont.truetype(bold_font if bold else regular_font, size)

    for edge in spec["edges"]:
        points = arrow_points(edge["points"], edge.get("curve", False))
        color = REVIEW if edge.get("review") else TASK
        draw.line([tuple(point) for point in points], fill=color, width=5, joint="curve")
        x, y = points[-1]
        px, py = next(p for p in reversed(points[:-1]) if abs(p[0] - x) + abs(p[1] - y) > 4)
        angle = atan2(y - py, x - px)
        tip = [(x, y)]
        for offset in (-pi / 5, pi / 5):
            tip.append((x - 16 * cos(angle + offset), y - 16 * sin(angle + offset)))
        draw.polygon(tip, fill=color)

    for node in spec["nodes"]:
        x1, y1, x2, y2 = node["rect"]
        fill, outline = PALETTES[node.get("style", "mint")]
        draw.rounded_rectangle((x1, y1, x2, y2), radius=20, fill=fill, outline=outline, width=2)
        x = (x1 + x2) / 2
        draw.text((x, y1 + 34), node["title"], font=font(30, True), fill=INK, anchor="mm")
        for i, line in enumerate(node.get("detail", [])):
            draw.text((x, y1 + 73 + 32 * i), line, font=font(22), fill=MUTED, anchor="mm")

    for edge in spec["edges"]:
        if "label" not in edge:
            continue
        x, y, label = edge["label"]
        label_font = font(edge.get("font_size", 22))
        width = label_font.getlength(label)
        draw.rounded_rectangle((x - width / 2 - 10, y - 17, x + width / 2 + 10, y + 17),
                               radius=8, fill=BACKGROUND)
        color = REVIEW if edge.get("review") else TASK
        draw.text((x, y), label, font=label_font, fill=color, anchor="mm")

    for panel in spec.get("panels", []):
        x1, y1, x2, y2 = panel["rect"]
        draw.rounded_rectangle((x1, y1, x2, y2), radius=17, fill="#edf4ee",
                               outline="#c3d5c9", width=2)
        draw.text((x1 + 26, y1 + 22), panel["title"], font=font(26, True), fill=INK)
        for i, line in enumerate(panel["detail"]):
            draw.text((x1 + 26, y1 + 62 + 35 * i), line, font=font(22), fill=MUTED)

    content = im.getbbox() if "crop" not in spec else tuple(spec["crop"])
    return im.crop(content)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--font", default="/System/Library/Fonts/STHeiti Light.ttc")
    parser.add_argument("--bold-font", default=None)
    args = parser.parse_args()
    bold_font = args.bold_font or (
        "/System/Library/Fonts/STHeiti Medium.ttc" if args.font == parser.get_default("font") else args.font
    )
    image = render(json.loads(args.spec.read_text(encoding="utf-8")), args.font, bold_font)
    with NamedTemporaryFile(dir=args.output.parent, suffix=".png", delete=False) as temp:
        temp_path = Path(temp.name)
    try:
        image.save(temp_path, format="PNG", optimize=True)
        temp_path.chmod(args.output.stat().st_mode & 0o777 if args.output.exists() else 0o644)
        os.replace(temp_path, args.output)
    finally:
        temp_path.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
