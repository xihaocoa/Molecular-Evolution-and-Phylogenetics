# Molecular Epidemiology of Pathogens: An Evolutionary Biology Approach

First Edition

The English text follows the revised Chinese book from the history, pathogen biology, molecular biology and mathematics essays through the three appendices and the reference list. The foundations precede Chapter 1 and are excluded from the contents. Page numbers depend on the font and TeX installation. Cross-language comparisons should use section and example numbers. The translation was prepared with machine assistance and awaits independent scientific copyediting.

Use XeLaTeX with a current TeX Live distribution and Latin Modern fonts. From this directory run the following commands. The first pass creates the table of contents. Check the page numbers after the second pass and repeat until stable.

```sh
xelatex -no-shell-escape -halt-on-error main.tex
xelatex -no-shell-escape -halt-on-error main.tex
```

Keep [the shared plates](../plates/README.md) in their original relative location. The [106 earlier English figures](figures) are included. See the [figure index](../../figures/README.md) to regenerate the standalone illustrations. The [supplementary plots](plots) illustrate additional worked examples. The chapter sources contain the equations in context.
