# Run the original targets in an isolated book tree, including their validators.
.DEFAULT_GOAL := all
BOOK := build/libro
# The reading edition follows the display settings in the Spanish master.
read-config = $(strip $(shell sed -n 's/^[[:space:]]*\\def\\$(1)[[:space:]]*{\([^}]*\)}.*/\1/p' master.tex | head -n 1))
OUTPUT_MODE ?= $(call read-config,ConfigOutputMode)
THEME ?= $(call read-config,ConfigTheme)
READING_PDF = $(if $(filter book-lite,$(OUTPUT_MODE)-$(THEME)),mistress,master).pdf
.PHONY: all prepare genesis pdf ebook genesis-ebook genesis-ebook-release genesis-ebook-check genesis-kdp genesis-kdp-paperback genesis-kdp-hardcover check clean
all pdf: genesis
	cp 01-genesis.pdf $(READING_PDF)
ebook: genesis-ebook-release

prepare: cover
	python3 prepare.py $(BOOK)

genesis: prepare
	$(MAKE) -C $(BOOK) $@
	cp $(BOOK)/01-genesis.pdf .

genesis-ebook genesis-ebook-release: prepare
	$(MAKE) -C $(BOOK) $@ EBOOK_COVER=genesis-es
	cp $(BOOK)/ebook/genesis.epub ebook/

genesis-ebook-check:
	python3 verify.py ebook/genesis.epub
	python3 ../ebook/validate.py ebook/genesis.epub
	epubcheck ebook/genesis.epub

genesis-kdp genesis-kdp-paperback genesis-kdp-hardcover genesis-kdp-vectorize: prepare
	mkdir -p pub/kdp
	$(MAKE) -C $(BOOK) $@ PRINT_OUTPUT_DIR="$(CURDIR)/pub/kdp"

check:
	python3 check.py

.PHONY: check-release desktop genesis-kdp-vectorize
check-release: check genesis-ebook-check
	python3 verify.py 01-genesis.pdf pub/kdp/01-genesis-interior-*-original.pdf
	python3 ebook/cover.py --check pub/kdp/01-genesis-cover-fancycover-8.25x11-original.pdf

DESKTOP ?= $(HOME)/Desktop
desktop: check-release
	python3 deliver.py "$(DESKTOP)"

clean:
	rm -rf build/libro

.PHONY: cover illustrations
cover: ebook/genesis-es.jpg ebook/genesis-es.png
ebook/genesis-es.jpg ebook/genesis-es.png &: ebook/cover.py ebook/cover.tex \
	../pub/covers/fancy/assets/front-textless.png ../pub/covers/fancy/cover.tex \
	../pub/covers/simple/cover.tex ../pub/covers/illustrated-background.tex \
	../bin/kdp_cover_geometry.py ../bin/print_publish_config.py ../bin/cover_artwork.py
	python3 ebook/cover.py

illustrations:
	python3 img/dibujos.py
	python3 ebook/img/diagramas.py
	mkdir -p build/map
	sed 's/id="seir"/id="seir" class="dark"/' img/seir.svg > build/map/dark.svg
	inkscape img/seir.svg -w 1816 -o build/map/light.png
	inkscape build/map/dark.svg -w 1816 -o build/map/dark.png
	for tone in light dark; do magick build/map/$$tone.png -sampling-factor 4:4:4 -quality 96 img/seir-$$tone.jpg; done
