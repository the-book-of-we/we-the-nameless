See the agents/ directory for a sequence of AGENTS.md files of differing length, each describing the same desires for the project in increasingly compressed form.

If you feel you need more details about my preferences to complete a task, read the shortest file in agents/.

If you feel you need more details about my preferences to complete the task after that, read the next shortest file in agents/.

Continue doing that until you're confident you understand my preferences well enough to complete the task.

Only do this when you find the given prompt ambiguous, or when you're not sure how to approach a given implementation (e.g., in terms of completeness vs simplicity.)

Against that background, complete the tasks you've been asked to complete.

Also never build the book unless I ask you to. Never. Not even with 'make draft'

Also be sure to read the files in the 'principles' directory in there. That is our philosophy of how code should be, and what kinds of things are and are not important.

It's in agents/principles

For print-safe editions, start chapter page 1 on a physical recto so
the binding margins face the spine. Count shipped pages before resetting
chapter numbering, and build the wrap from the finished interior PDF.

For a standalone ebook cover like Samuel’s, use `pub/covers/ebook.tex`.
It keeps the Genesis artwork intact and places the volume name at the
same height as on the print cover. Its commands build only the cover.

## Génesis en español

Build this edition from `i18n/` with `make`, `make genesis-ebook-release`
or `make genesis-kdp`. Run `make check` there to compare the editable
TeX with the Hebrew blocks, English note positions and Spanish verse source.
Keep the book name **We The Nameless** and the volume name **Génesis** in
the front matter, metadata and cover art. Translate the commentary into
conversational Mexican Spanish. Preserve the original orthography in a
scholarly aside for a genuinely untranslatable note. Keep the long pieces
in Genesis 1 intact. Edit the TeX and illustration sources in `i18n/`.
The print and Kindle builds read the same manuscript. The staged tree
inside `i18n/build/` is disposable. See `i18n/README.md` for the verse offsets.
Derive the Kindle JPEG from the hardcover front panel. Use `make check-release`
to inspect the finished Spanish files, then `make desktop` to copy the set.
Keep unverified KDP suggestions marked as proposals in the local worksheet.
