# .latexmkrc -- shared by all four notes (used by `make`, VS Code LaTeX Workshop, CI)
$pdf_mode    = 4;                    # LuaLaTeX
$lualatex    = 'lualatex -shell-escape -file-line-error -synctex=1 -interaction=nonstopmode %O %S';
$bibtex_use  = 2;                    # run biber when needed; remove .bbl with -C
$biber       = 'biber %O %S';
$out_dir     = 'build';
$max_repeat  = 6;

# \include writes one .aux per file: mirror the directories used in main.tex
if (open(my $fh, '<', 'main.tex')) {
  my %d;
  while (<$fh>) { $d{$1}++ if /^\s*\\(?:include|input)\{([^}]+)\/[^\/}]+\}/; }
  close $fh;
  system("mkdir -p build/$_") for keys %d;
}
