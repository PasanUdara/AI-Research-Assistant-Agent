"""
Generate PNG and favicon assets from SVG source files.
Usage:
    python scripts/generate_assets.py --svg static/img/logo_astra.svg --out static/img/

This script requires `cairosvg` and `Pillow` (for .ico creation):
    pip install cairosvg pillow

It will create:
 - logo_astra-256.png
 - logo_astra-128.png
 - favicon-32x32.png
 - favicon.ico

If dependencies are missing, the script exits with an explanatory message.
"""
import os
import sys
from pathlib import Path

try:
    import cairosvg
except Exception as e:
    print("Missing dependency: cairosvg. Install with: pip install cairosvg")
    sys.exit(2)

try:
    from PIL import Image
except Exception:
    print("Missing dependency: Pillow. Install with: pip install pillow")
    sys.exit(2)

import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--svg", required=True, help="Path to source SVG")
parser.add_argument("--out", required=True, help="Output directory")
args = parser.parse_args()

svg_path = Path(args.svg)
out_dir = Path(args.out)
out_dir.mkdir(parents=True, exist_ok=True)

if not svg_path.exists():
    print(f"SVG not found: {svg_path}")
    sys.exit(1)

# Render PNG sizes
sizes = [256, 128, 64]
basename = svg_path.stem
png_paths = []
for s in sizes:
    out_png = out_dir / f"{basename}-{s}.png"
    cairosvg.svg2png(url=str(svg_path), write_to=str(out_png), output_width=s, output_height=s)
    png_paths.append(out_png)
    print(f"Wrote {out_png}")

# Create favicon PNG 32x32 and ICO
favicon_png = out_dir / "favicon-32x32.png"
cairosvg.svg2png(url=str(svg_path), write_to=str(favicon_png), output_width=32, output_height=32)
print(f"Wrote {favicon_png}")

# Build .ico from generated PNGs (Windows favicons often include multiple sizes)
ico_path = out_dir / "favicon.ico"
images = [Image.open(p).convert("RGBA") for p in png_paths if p.exists()]
# ensure at least one image
if images:
    # Pillow expects a list of sizes in save for .ico
    images[0].save(ico_path, format='ICO', sizes=[(256,256),(128,128),(64,64),(32,32)])
    print(f"Wrote {ico_path}")
else:
    print("No PNGs available to build ICO")

print("Asset generation complete.")
