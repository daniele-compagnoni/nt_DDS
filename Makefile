# Makefile -- convenience wrapper around latexmk and the tools/ scripts
.PHONY: all pdf print styleguide exemplar chapter clean distclean extract status lint figures-check watch

all: pdf

pdf:                       ## full book -> build/main.pdf
	latexmk -lualatex -shell-escape main.tex

chapter:                   ## make chapter CH=ch08  (partial build into build/main.pdf; run `make` for the full book)
	@test -n "$(CH)" || (echo "usage: make chapter CH=ch08"; exit 1)
	latexmk -lualatex -shell-escape \
	  -usepretex='\def\onlychapters{$(shell ls chapters/$(CH)_*.tex | sed 's/\.tex$$//' | head -1)}' main.tex

print:                     ## black & white, paper-ready build -> build/main_print.pdf
	latexmk -lualatex -shell-escape -jobname=main_print \
	  -usepretex='\def\dsprintbuild{}' main.tex

styleguide:                ## compile the visual reference for every environment
	latexmk -lualatex -shell-escape -outdir=build/styleguide styleguide.tex

exemplar:                  ## compile the gold-standard exemplar chapter
	mkdir -p build/exemplar/plan/exemplar
	latexmk -lualatex -shell-escape -outdir=build/exemplar plan/exemplar/exemplar.tex

watch:                     ## rebuild on save
	latexmk -lualatex -shell-escape -pvc main.tex

extract:                   ## (re)extract text + images from material/ into sources/
	python3 tools/extract_all.py

status:                    ## per-chapter progress table
	python3 tools/status.py

lint:                      ## structural checks on the chapters (exit 1 on problems)
	python3 tools/lint.py

figures-check:             ## every image used exists and has provenance
	python3 tools/figure.py check

clean:
	latexmk -C
distclean: clean
	rm -rf build
