# latexmkrc -- used by `make`, VS Code LaTeX Workshop and the GitHub workflow
$pdf_mode = 4;                       # LuaLaTeX
$lualatex = 'lualatex -shell-escape -interaction=nonstopmode -file-line-error %O %S';
$bibtex_use = 2;                     # run biber when needed, clean .bbl with -C
$out_dir = 'build';
$biber = 'biber %O %S';
$max_repeat = 6;

# \include writes one .aux per file: create the mirror directories
foreach my $d (qw(frontmatter chapters appendices backmatter)) { system("mkdir -p build/$d"); }

# makeindex: latexmk's built-in idx->ind rule is used (works with $out_dir)
