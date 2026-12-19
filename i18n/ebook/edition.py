"""Spanish labels for the shared Pandoc renderer. All prose comes from the TeX."""
import shutil

# Translate the renderer's own controls and captions, never search and replace the
# manuscript. Genesis is a display name there, distinct from the directory slug.
LABELS = {
    # Keep the public verse anchors stable across languages, including 2:25.
    '.lower()).strip("-")': '.lower().replace("é", "e")).strip("-")',
    '"Genesis"': '"Génesis"',
    'PUBLICATION_KEY = "we-the-nameless"': 'PUBLICATION_KEY = "we-the-nameless:es-MX"',
    'en-US': 'es-MX',
    '<em>or</em>': '<em>o</em>',
    'We: The Nameless': 'We The Nameless',
    '#### Fragment ': '#### Fragmento ',
    '# Contents': '# Índice',
    '# The Authors': '# Los autores',
    '# The Source Fonts': '# Las tipografías de las fuentes',
    '# The Primeval Sources': '# Las fuentes primigenias',
    '# Translation': '# Traducción',
    'aria-label="Books"': 'aria-label="Libros"',
    'The History of the Alphabet, Page': 'Historia del alfabeto, página',
    'The History of the Alphabet, page': 'Historia del alfabeto, página',
    "Publisher's Introduction": 'Introducción del editor',
    "chapter.title() if chapter == 'apocrypha'": "'· Apócrifos' if chapter == 'apocrypha'",
    '(Begin Midrash)': '(Empieza el midrash)',
    '(End Midrash)': '(Fin del midrash)',
    '"Other": "Other"': '"Other": "Otra"',
    '"X": "Other"': '"X": "Otra"',
    'Book of Records': 'Libro de los Registros',
    'Textual difference': 'Diferencia textual',
    'Diagram from the print edition.': 'Diagrama de la edición impresa.',
    'Jacob, depicted as an old man with a staff.': 'Jacob ya viejo, con su bastón.',
    'Joseph bows before Jacob, with Ephraim and Manasseh between them.': 'José se inclina ante Jacob. Entre ellos están Efraín y Manasés.',
    "Joseph stands before Jacob; Jacob's hands reach toward the two boys without crossing.": 'Jacob extiende las manos hacia los dos niños sin cruzarlas, frente a José.',
    'Jacob crosses his hands, placing his right on Ephraim and his left on Manasseh.': 'Jacob cruza las manos. La derecha sobre Efraín, la izquierda sobre Manasés.',
    "Joseph raises his arms in disapproval of Jacob's crossed hands.": 'José alza los brazos al ver las manos cruzadas de Jacob.',
    'Egyptian hieroglyphs: Not good, dad.': 'Jeroglíficos egipcios. Así no, papá.',
    'Egyptian hieroglyphs: Set your right hand on his head.': 'Jeroglíficos egipcios. Ponle la mano derecha en la cabeza.',
    "Jacob keeps his hands crossed despite Joseph's objection.": 'Jacob sigue con las manos cruzadas a pesar de las protestas de José.',
    'alt = html.escape(path.stem.replace("-", " ").replace("_", " "))': 'alt = image_caption(path.stem)',
    # The special El-Eve-n label is itself typeset TeX.
    '{reference_chapter}:{number}</a>': '{reference_chapter}:{tex_to_markdown(number, compact=True)}</a>',
}

NOTICES = r'''
def image_caption(stem):
    if stem.startswith("the-twelve-tribes"):
        return "Las doce tribus de Israel, historieta " + stem[-1]
    return {"genesis-33-map": "Los caminos de Jacob y Esaú",
            "brick-300ppi": "Un ladrillo", "mandrake": "Una mandrágora",
            "seir": "Seír"}.get(stem, stem)

def publication_notices():
    lines = []
    for n, name in enumerate(("NoticeOne", "NoticeTwo"), 1):
        prose = master_command(name).replace(r"\medskip", "").replace(r"\bigskip", "")
        lines += [f'# Aviso de los editores {n} {{.front-heading .visually-hidden}}', "",
                  '::: {.aviso}', "", tex_to_markdown(prose), "", publication_logo(), "", ':::', ""]
    return lines

'''


def prepare_ebook(root, book):
    renderer = root / 'ebook/build.py'
    target = book / 'ebook/build.py'
    source = renderer.read_text()
    for original, translated in LABELS.items():
        if original not in source:
            raise ValueError(f'ebook/build.py: missing {original!r}')
        source = source.replace(original, translated)
    # Preserve material printed between a chapter title and its first verse,
    # including Abram's inscription. Chapter 3 opens with 2:25 before its title.
    anchor = "        verse_occurrences: dict[str, int] = {}"
    if anchor not in source:
        raise ValueError("Could not find the verse loop in ebook/build.py")
    source = source.replace(anchor, r"""
        if chapter_match:
            lead = strip_comments(source)[chapter_match.end():].split(r"\Verse", 1)[0].strip()
            if lead:
                lines += [tex_to_markdown(lead.replace("\n\n", r"\\")), ""]
""" + anchor)
    start = source.index('def publication_notices()')
    end = source.index('def alphabet_history()', start)
    target.write_text(source[:start] + NOTICES + source[end:])
    shutil.copymode(renderer, target)
    css = (root / 'ebook/epub.css').read_text()
    (book / 'ebook/epub.css').write_text(css + """
.aviso { text-align: center; font-family: monospace; font-size: .87em; }
.aviso .publication-logo { display: block; margin: 2em auto; width: 5em; height: 4em; }
""")
