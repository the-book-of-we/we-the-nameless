"""Render the labeled scenes in Genesis 48 directly from the Spanish print source."""
from pathlib import Path
import re
import subprocess
import sys

images = Path(__file__).resolve().parent
edition = images.parents[1]
root = edition.parent
work = edition / "build/diagramas"
work.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(root))
from ebook.build import parse_verses

chapter = (edition / "01-genesis/48.tex").read_text()
preamble = (edition / "master.tex").read_text().split(r"\begin{document}", 1)[0]
figures = {}
for number, _, _, commentary in parse_verses(chapter):
    if r"\JacobFamilyPeople" in commentary:
        scene, = re.findall(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", commentary, re.S)
        figures[number] = r"\noindent" + scene

source = work / "familia.tex"
source.write_text(preamble + r"\begin{document}\pagestyle{empty}" + "\n" +
                  "\n\\clearpage\n".join(figures.values()) + "\n" + r"\end{document}")


def run(*args):
    subprocess.run(args, check=True, cwd=root)


run("lualatex", "-halt-on-error", "-interaction=batchmode", f"-output-directory={work}", source)
run("pdfcrop", "--margins", "4", work / "familia.pdf", work / "escenas.pdf")
for page, number in enumerate(figures, 1):
    run("pdftocairo", "-f", str(page), "-l", str(page), "-singlefile", "-png",
        "-scale-to", "1500", work / "escenas.pdf", images / f"genesis-48-{number}")
