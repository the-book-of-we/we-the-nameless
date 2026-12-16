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
