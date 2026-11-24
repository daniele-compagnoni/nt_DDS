# ============================================================
# Makefile -- shared by all four notes (only NAME differs)
#   make              screen version        -> $(NAME)_notes.pdf
#   make print        print layout (black links)
#   make mono         print layout, greyscale
#   make draft        screen version WITHOUT solutions (self-test)
#   make final        print version; fails on any \todo / \verify
#   make chapter CH=name   compile only one chapter (substring of its file name)
#   make clean        remove build/ and the copied PDFs
# All LaTeX output goes to build/; finished PDFs are copied here (git-ignored).
# ============================================================
NAME    = DDS
LATEXMK = latexmk -lualatex -outdir=build
MAIN    = main.tex

.PHONY: pdf print mono draft final chapter clean distclean styleguide exemplar watch extract status lint figures-check
pdf:
	$(LATEXMK) -jobname=main $(MAIN)
	cp build/main.pdf $(NAME)_notes.pdf
print:
	$(LATEXMK) -jobname=main-print -usepretex='\def\PRINTVERSION{1}' $(MAIN)
	cp build/main-print.pdf $(NAME)_notes_print.pdf
mono:
	$(LATEXMK) -jobname=main-mono -usepretex='\def\PRINTVERSION{1}\def\GRAYSCALE{1}' $(MAIN)
	cp build/main-mono.pdf $(NAME)_notes_mono.pdf
draft:
	$(LATEXMK) -jobname=main-draft -usepretex='\def\NOSOLUTIONS{1}' $(MAIN)
	cp build/main-draft.pdf $(NAME)_notes_draft.pdf
final:
	$(LATEXMK) -jobname=main-final -usepretex='\def\PRINTVERSION{1}\def\FINAL{1}' $(MAIN)
	cp build/main-final.pdf $(NAME)_notes_final.pdf
chapter:
	@test -n "$(CH)" || { echo "usage: make chapter CH=<part of the file name>"; exit 1; }
	@f=$$(grep -hoE '\\include\{[^}]*$(CH)[^}]*\}' $(wildcard $(MAIN) chapters/_index.tex appendices/_index.tex) | head -1 | sed 's/\\include{//;s/}//'); \
	 test -n "$$f" || { echo "no \\include matching CH=$(CH) in $(MAIN)"; exit 1; }; \
	 echo "building only $$f"; \
	 $(LATEXMK) -jobname=main-chapter -usepretex="\def\ONLYCHAPTER{$$f}" $(MAIN)
styleguide:
	latexmk -lualatex -shell-escape -outdir=build/styleguide styleguide.tex
exemplar:
	mkdir -p build/exemplar/plan/exemplar
	latexmk -lualatex -shell-escape -outdir=build/exemplar plan/exemplar/exemplar.tex
watch:
	latexmk -lualatex -outdir=build -shell-escape -pvc main.tex
extract:
	python3 tools/extract_all.py
status:
	python3 tools/status.py
lint:
	python3 tools/lint.py
figures-check:
	python3 tools/figure.py check
clean:
	-latexmk -C -outdir=build
	-rm -r build
	-rm -f $(NAME)_notes*.pdf
distclean: clean
