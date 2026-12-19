"""Copy one checked set of Spanish files and their local KDP worksheet."""
from filecmp import cmp
from pathlib import Path
import re
import shutil
import subprocess
import sys

sys.path.insert(0, str(Path('../bin').resolve()))
from print_publish_config import profiles

prefix = 'We-The-Nameless-Genesis-ES'
destination = Path(sys.argv[1]).expanduser()
files = {
    prefix + '.pdf': Path('01-genesis.pdf'),
    prefix + '-Kindle.epub': Path('ebook/genesis.epub'),
    prefix + '-Kindle-cover.jpg': Path('ebook/genesis-es.jpg'),
}
proof, kindle, cover = files
formats = [f'<h3>Kindle</h3><a href="{kindle}">Libro EPUB</a> · <a href="{cover}">Portada JPEG</a>']


def details(path):
    output = subprocess.check_output(['pdfinfo', path], text=True)
    pages = int(re.search(r'Pages:\s+(\d+)', output)[1])
    dims = re.search(r'Page size:\s+([\d.]+) x ([\d.]+)', output)
    return pages, tuple(float(v) for v in dims.groups())


for profile in profiles():
    binding = profile.binding
    label = {'paperback': 'Pasta blanda', 'hardcover': 'Pasta dura'}[binding]
    links = []
    for segment, name in [('interior', 'Interior'), ('cover', 'Cubierta')]:
        pdf = f'01-genesis-{segment}-{profile.key}'
        path = Path('pub/kdp') / f'{pdf}-vectorized.pdf'
        original = path.with_name(f'{pdf}-original.pdf')
        pages, size = details(path)
        original_pages, original_size = details(original)
        assert pages == original_pages and all(abs(a-b) < .1 for a, b in zip(size, original_size)), path
        assert path.stat().st_mtime >= original.stat().st_mtime, f'Vectoriza de nuevo {original}'
        if segment == 'interior':
            assert all(abs(72*v-s) < .1 for v, s in zip(profile.dimensions, size)), path
            formats.append(f'<h3>{label} · {profile.trim.replace("x", " × ")} pulgadas · {pages} páginas</h3>')
        else:
            assert pages == 1, path
        filename = f'{prefix}-{binding}-{segment}-vectorized.pdf'
        files[filename] = path
        links.append(f'<a href="{filename}">{name} PDF</a>')
    formats.append(' · '.join(links))

sheet = Path('esp/kdp.html').read_text()
sheet = sheet.replace('@FORMATS@', '\n'.join(formats)).replace('@KINDLE_COVER@', cover).replace('@PROOF@', proof)
keywords = re.findall(r'<div class="campo">([^<]+)</div>', sheet)
assert len(set(keywords)) == len(keywords) == 7 and all(0 < len(s) <= 50 for s in keywords)
assert set(re.findall(r'(?:src|href)="(?!https://)([^"]+)"', sheet)) == set(files)

destination.mkdir(exist_ok=True, parents=True)
for filename, path in files.items():
    target = destination / filename
    shutil.copyfile(path, target)
    assert cmp(path, target, shallow=False), target
    print(target)
guide = destination / f'{prefix}-KDP.html'
guide.write_text(sheet)
print(guide)
