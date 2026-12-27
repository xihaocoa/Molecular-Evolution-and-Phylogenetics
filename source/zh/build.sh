#!/bin/sh
set -eu
cd "$(dirname "$0")"
for book in main primer
do
    xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error "$book.tex"
    bibtex "$book"
    xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error "$book.tex"
    xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error "$book.tex"
    xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error "$book.tex"
done
