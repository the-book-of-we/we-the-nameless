"""Stage the Spanish manuscript next to the original Makefile and print tools."""
import sys
from pathlib import Path
import shutil

root = Path('..')
book = Path(sys.argv[1])
book.mkdir(parents=True, exist_ok=True)


def link(source, target):
    target.parent.mkdir(exist_ok=True, parents=True)
    if target.is_symlink():
        if target.resolve() == source.resolve():
            return
        target.unlink()
    target.symlink_to(source.resolve(strict=True))


def localize(path, labels):
    text = path.read_text()
    for label, translation in labels.items():
        if label not in text:
            raise ValueError(f'{path}: missing {label!r}')
        text = text.replace(label, translation)
    path.write_text(text)


for name in ['Makefile', '10-dudetheyreontome/structure.tex', 'ld-logo.tex', 'fonts', 'translations', 'img/brick-300ppi.png', 'img/brick.png',
             '01-genesis/include/mandrake.png', 'ebook/Makefile', 'ebook/validate.py']:
    link(root / name, book / name)
for image in (root / 'ebook/img').glob('*.png'):
    if image.stem.startswith('publisher-page-'):
        continue  # Both notices are typeset from master.tex.
    local = Path('ebook/img') / image.name
    link(local if local.exists() else image, book / local)
for suffix in ['light', 'dark']:
    name = f'seir-{suffix}.jpg'
    link(Path('img') / name, book / '01-genesis/include' / name)
link(Path('img/seir-light.jpg'), book / '01-genesis/include/seir.jpg')
for directory in ['bin', 'pub/covers']:
    shutil.copytree(root / directory, book / directory, dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
for name in ['master.tex', 'ebook/metadata.yaml']:
    link(Path(name), book / name)
for chapter in Path('01-genesis').glob('*.tex'):
    link(chapter, book / chapter)
for name in ['genesis-33-map.png', 'comics']:
    link(Path('img') / name, book / 'img' / name)
link(Path('ebook/genesis-es.jpg'), book / 'img/covers/genesis-es.jpg')
localize(book / 'bin/book-subset', {
    r'\BookHeading{Contents}': r'\BookHeading{Índice}',
    '{title} Apocrypha': '{title} · Apócrifos',
})
localize(book / 'pub/covers/simple/cover.tex', {
    r'\CoverVolume}': 'Génesis}',
})
# Use the full brick photograph in print. The smaller derivative is for
# the reading edition. Size the mandrake for the widest print stock and
# omit opaque alpha channels so the press never sees a transparency mask.
sys.path.insert(0, str((root / 'bin').resolve()))
from print_publish_config import profiles
pixels = int(300 * max(profile.dimensions[0] for profile in profiles()))
localize(book / 'bin/print-assets', {
    "'img/brick-300ppi.png'": "'img/brick.png'",
    "'-resize', '145%'": f"'-resize', '{pixels}x<'",
    '        src = ROOT / source': '''        if name.endswith('.png'):
            options = [*options, '-background', 'white', '-alpha', 'remove', '-alpha', 'off']
        src = ROOT / source''',
})
from ebook.edition import prepare_ebook
prepare_ebook(root, book)
