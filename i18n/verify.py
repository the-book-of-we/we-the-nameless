"""Inspect the finished Spanish book independently of the TeX build."""
from collections import defaultdict
import re
import subprocess
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from check import book, parse_verses


def counts():
    chapters = sorted(book.glob('??.tex'))
    verses = sum(len(parse_verses(p.read_text())) for p in chapters)
    quotes = sum(p.read_text().count(r'\textit{Original}\quad') for p in book.glob('*.tex'))
    fragments = (book / 'apocrypha.tex').read_text().count(r'\ApocryphonVerse{')
    return verses, quotes, fragments


def prose(text, fragments):
    text = ' '.join(text.split())
    for phrase in ('Yin y Yang', 'Códice de', 'Leningrado', 'tantito pedo', 'Eres la neta',
                   'Atentamente,', 'wethenameless.com', 'root@thedynamiclinker.com',
                   'INSCRIPCIÓN DE ABRAM', 'Génesis 2:25', 'Génesis 50:26',
                   'Transcurre un silencio cómplice.'):
        assert phrase in text, phrase
    for phrase in ('Nosotros, los sin nombre', 'Fragment 1', 'THE INSCRIPTION', 'Ephraim', 'Manasseh', '\ufffd'):
        assert phrase not in text, phrase
    assert text.count('Fragmento 1') == fragments


def epub(path):
    verses, quotes, fragments = counts()
    with ZipFile(path) as archive:
        assert archive.testzip() is None
        docs = [ET.fromstring(archive.read(p)) for p in archive.namelist() if p.endswith('.xhtml')]
        package = ET.fromstring(archive.read(next(p for p in archive.namelist() if p.endswith('.opf'))))
        assert package.findtext('.//{*}title') == 'We The Nameless: Génesis'
        assert package.findtext('.//{*}language') == 'es-MX'
        elements = [e for doc in docs for e in doc.iter()]
        assert sum(e.get('class') == 'verse-reference' for e in elements) == verses
        assert sum(e.tag.endswith('}em') and e.text == 'Original' for e in elements) == quotes
        ids = [e.get('id') for e in elements]
        assert ids.index('genesis-3') < ids.index('genesis-2-25') < ids.index('genesis-3-1')
        prose(' '.join(' '.join(d.itertext()) for d in docs), fragments)
        images = {archive.read(p) for p in archive.namelist() if p.endswith(('.jpg', '.jpeg', '.png'))}
        translated = [Path('ebook/genesis-es.jpg'), Path('img/seir-light.jpg'), Path('img/genesis-33-map.png'),
                      *Path('ebook/img').glob('*.png'), *Path('img/comics').glob('*.png')]
        for image in translated:
            assert image.read_bytes() in images, image
    print(f'{path}: {verses} bloques, {quotes} notas con el original, {len(translated)} imágenes cotejadas.')


def pdf(path):
    verses, _, fragments = counts()
    raw = subprocess.check_output(['pdftotext', '-layout', path, '-']).decode()
    # In the wide trim Poppler interleaves the marginal note with the
    # main paragraph, so the two halves need only share a page.
    assert any('Códice de' in page and 'Leningrado' in page for page in raw.split('\f'))
    prose(raw, fragments)
    pages = ET.fromstring(subprocess.check_output(['pdftotext', '-bbox', path, '-'])).findall('.//{*}page')
    by_size = defaultdict(list)
    for number, page in enumerate(pages, 1):
        width, height = map(float, (page.get('width'), page.get('height')))
        words = [(w.text or '', *[float(w.get(k)) for k in ('xMin', 'yMin', 'xMax', 'yMax')])
                 for w in page.findall('{*}word')]
        for word, x, y, right, bottom in words:
            assert min(x, y, width-right, height-bottom) >= 0, (number, word)
        # Verse headings form the most frequent group of centered citations.
        # Measure their type from this PDF so the check follows trim and font changes.
        for a, b in zip(words, words[1:]):
            if (a[0] != 'Génesis' or not re.match(r'^\d+:', b[0]) or
                    abs(a[2]-b[2]) > 1 or abs((a[1]+b[3])/2-width/2) > width/8):
                continue
            size = round(a[4] - a[2], 2)
            has_body = any(a[4] < y < a[4] + 3*size and bottom-y > size/2 and x < width/2
                           for _, x, y, right, bottom in words)
            by_size[size].append((number, b[0], has_body))
    headings = max(by_size.values(), key=len)
    references = len(headings)
    assert references == verses, (path, references, verses)
    for number, label, has_body in headings:
        assert has_body, (path, number, label)
    print(f'{path}: {len(pages)} páginas, {references} referencias numéricas con texto en la misma página.')


if __name__ == '__main__':
    for filename in sys.argv[1:]:
        path = Path(filename)
        {'.epub': epub, '.pdf': pdf}[path.suffix](path)
