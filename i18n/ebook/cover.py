"""Render the front of the hardcover, or compare it with a finished wrap."""
import argparse
import os
from pathlib import Path
import re
import subprocess
import sys
from PIL import Image, ImageChops, ImageStat

here = Path(__file__).resolve().parent
root = here.parents[1]
work = root / 'i18n/build/portada'
work.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(root / 'bin'))
from cover_artwork import prepare_artwork
from kdp_cover_geometry import geometry, tex_dimensions
from print_publish_config import profiles

case, = (p for p in profiles() if p.binding == 'hardcover')
# The back and spine fall outside the export, so any page count works.
trim = case.dimensions
g = geometry(1, *trim, 'premium-color', case.binding)
dpi = 300


def render(pdf, target, fmt):
    info = subprocess.check_output(['pdfinfo', pdf], text=True)
    width, height = (float(v) / 72 for v in re.search(
        r'Page size:\s+([\d.]+) x ([\d.]+) pts', info).groups())
    if abs(height - g['height']) > .001 or width <= 2 * g['panel_width']:
        raise ValueError(f'{pdf} is not a {case.trim} hardcover wrap')
    box = ['-x', str(round(dpi * (width - g['wrap'] - g['panel_width']))),
           '-y', str(round(dpi * g['wrap'])),
           '-W', str(round(dpi * g['panel_width'])),
           '-H', str(round(dpi * g['panel_height']))]
    opts = ['-jpegopt', 'quality=98,optimize=y'] if fmt == 'jpeg' else []
    subprocess.run(['pdftocairo', '-singlefile', '-r', str(dpi), *box,
                    '-' + fmt, *opts, pdf, target], check=True)


def build():
    (work / 'dimensions.tex').write_text(tex_dimensions(g, *trim))
    prepare_artwork(g, work / 'artwork')
    with (work / 'build.log').open('w') as log:
        for _ in range(2):  # TikZ remembers page anchors on the first pass.
            subprocess.run(['lualatex', '-interaction=nonstopmode', '-halt-on-error',
                            f'-output-directory={work}', here / 'cover.tex'],
                           check=True, stdout=log)
    for fmt in ('png', 'jpeg'):
        render(work / 'cover.pdf', here / 'genesis-es', fmt)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', type=Path, metavar='WRAP.pdf')
    args = parser.parse_args()
    if args.check:
        # Use the searchable print original to catch even a one-letter change.
        text = subprocess.check_output(['pdftotext', args.check, '-'], text=True)
        if any(word not in text for word in ('We', 'The Nameless', 'Génesis')):
            raise SystemExit('Check the title and volume on the searchable hardcover wrap.')
        render(args.check, work / 'print', 'png')
        with Image.open(work / 'print.png') as printed, Image.open(here / 'genesis-es.png') as kindle:
            # Rounding the variable spine can move the crop by up to one pixel.
            error = min(max(ImageStat.Stat(ImageChops.difference(
                printed, ImageChops.offset(kindle, dx, 0))).mean) for dx in (-1, 0, 1))
            print(f'Largest mean channel difference from hardcover: {error:.3f}/255')
            if error > 1.5:
                raise SystemExit('Check the cover artwork and title against the printed front.')
    else:
        os.chdir(root)
        build()
