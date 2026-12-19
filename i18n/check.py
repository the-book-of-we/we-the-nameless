"""Compare the editable edition to its two sources, without building a book."""
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path('..').resolve()))
from ebook.build import group, parse_verses

book = Path('01-genesis')
bible = {}
for line in Path('esp/genesis.txt').read_text().splitlines():
    chapter, verse, text = line.split(' ', 2)
    key = int(chapter), int(verse)
    assert key not in bible, key
    bible[key] = text


def notes(body):
    return [group(body, m.end())[0] for m in re.finditer(
        r'\\(?:f[ABC]|footnote|hangingfootnote)\b(?:\[[^]]+\])?\s*', body)]


def plain(body):
    for note in notes(body):
        body = body.replace('{' + note + '}', '{}', 1)
    return ' '.join(re.sub(r'\\[A-Za-z]+|[{}]', '', body).split())


def normalized(text):
    return ''.join(text.split())


def check():
    chapters = sorted(book.glob('??.tex'))
    assert [int(p.stem) for p in chapters] == sorted({ch for ch, _ in bible})
    covered = set()
    total = literal = count = en_words = es_words = 0
    first_half = None
    for path in chapters:
        chapter = int(path.stem)
        english = parse_verses((Path('..') / path).read_text())
        spanish = parse_verses(path.read_text())
        for original, translated in zip(english, spanish, strict=True):
            number, hebrew, verse, commentary = translated
            label, source, _, before = original
            where = f'{chapter}:{number}'
            total += 1
            assert number == label.replace('{Eve}', '{Eva}'), where
            assert normalized(hebrew) == normalized(source), where
            assert bool(commentary.strip()) == bool(before.strip()), where
            assert not before.strip() or before.strip() != commentary.strip(), where
            en_words += len(before.split())
            es_words += len(commentary.split())
            for old, new in zip(notes(before), notes(commentary), strict=True):
                count += 1
                if r'\textit{Original}\quad' in new:
                    assert normalized(old) in normalized(new), where
                    literal += 1
            # WTN puts the last verse of ch. 2 in 03.tex. Hebrew ch. 32
            # starts one verse earlier than the Spanish edition's ch. 32.
            text = plain(verse)
            if number == '6-7':
                assert chapter == 2 and text == bible[2, 6] + ' ' + bible[2, 7]
                key = (2, 7)
                text = bible[key]
            elif '{Eva}' in number:
                key = (2, 11)  # the alternate spelling of eleven
            elif number == '24a':
                # Preserve WTN's blank line. The BLL reading is in a note.
                first_half = notes(verse)[0].split('«')[1].split('»')[0]
                continue
            elif number == '24b':
                text = first_half + ' ' + text
                key = (49, 24)
            elif chapter == 32:
                key = (31, 55) if number == '1' else (32, int(number) - 1)
            else:
                key = (2 if where == '3:25' else chapter, int(number))
            assert text == bible[key], (where, text, bible[key])
            covered.add(key)
    assert covered == set(bible), set(bible) - covered
    first = (book / '01.tex').read_text()
    assert 'Yin y Yang' in first and 'Códice de Leningrado' in first
    assert r'\textit{Original}\quad' not in first  # These notes are translated in full.
    opening = dict((verse, prose) for verse, _, _, prose in parse_verses(first))
    source = parse_verses((Path('..') / book / '01.tex').read_text())
    for verse, _, _, prose in source:
        if verse in ('14', '21'):
            assert len(opening[verse].split()) >= 0.8 * len(prose.split()), verse
    appendix = book / 'apocrypha.tex'
    quoted = 0
    for original, translated in zip(notes((Path('..') / appendix).read_text()), notes(appendix.read_text()), strict=True):
        if r'\textit{Original}\quad' in translated:
            assert normalized(original) in normalized(translated)
            quoted += 1
    print(f'{len(chapters)} capítulos, {len(covered)} versículos cotejados, {total} bloques.')
    print(f'{count} notas de comentario, {literal} reproducidas literalmente.')
    print(f'Notas reproducidas literalmente en los apócrifos: {quoted}.')
    print(f'Extensión de los comentarios (palabras con TeX): {es_words / en_words:.1%} del original.')


if __name__ == '__main__':
    check()
