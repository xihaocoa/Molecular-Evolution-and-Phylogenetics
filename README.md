# Molecular Epidemiology of Pathogens: An Evolutionary Biology Approach

[Read online](https://xihaocoa.github.io/Molecular-Evolution-and-Phylogenetics/#en/history) · [中文说明](README.zh-CN.md) · [Chinese textbook](books/Pathogen-Evolution-zh.pdf) · [English first edition](books/Pathogen-Evolution-en.pdf) · [Reading chapters](notebooks/README.md) · [Figure sources](figures/README.md)

**Xihao Cao · Gemini**  
First Edition · 2026-12-07

College of Preventive Veterinary Medicine  
China Agricultural University

In 1854, what could a household's water bill tell John Snow about cholera? A century and a half later, what could matching bacterial fingerprints tell an investigator about contact between two patients? Both questions require us to decide what an observation represents. The same question recurs when we count gene copies in fruit flies, compare molecular distances and interpret a dated tree.

## Read the first edition

The expanded Chinese and English texts have 388 and 533 pages respectively. Four essays on the history of microbiology and evolutionary genetics, pathogens, molecular biology and mathematics lead into 18 chapters with 96 numbered sections, 87 chapter exercises with answers, integrated problems, three appendices and references.

Open [docs/index.html](docs/index.html) in a current browser after extracting the archive. The reader works offline. Choose the title to open the history essay. The contents begin with Chapter 1. Switch language in place, search the current language, enlarge illustrations and reveal answers. The six adjustable figures demonstrate drift, distance correction, clock dating, split distance, standardisation and diversity. GitHub Pages serves the same reader from the docs folder after deployment.

## Study materials

| Resource | Use |
|---|---|
| [Chapter programs](code/README.md) | An R script and a separate bilingual RStudio practical for each chapter, with links to additional files |
| [Illustrations](figures/README.md) | Figure index, scripts, data and sources for the new historical plates and simulation panels |
| [English questions](exercises/en) · [中文习题](exercises/zh) | Chapter question sheets |
| [English solutions](solutions/en) · [中文解答](solutions/zh) | Corresponding worked answers |
| [Reading chapters](notebooks/README.md) | Text and illustrations used to build the bilingual reader |
| [Appendix C](code/appC/README.md) | Checks for the four- and eight-specimen teaching data |
| [Chinese sources](source/zh/README.md) · [English sources](source/en/README.md) | Print layout, chapter files and bibliography |

In Chapter 1, the counts for the scarlet tiger moth come from the original notes. The five drift illustrations are new simulations. The input counts, model and output tables are documented in [the chapter folder](code/ch01). Scripts and editable R Markdown practicals are separate from the two books and the reader.

## Rebuilding the material

Run the following commands at the repository root. The first two use the Python standard library. The figure script needs R. The reader builder needs Pandoc with MathML support.

```sh
python source/zh/check_examples.py
python source/zh/quartet_lab.py
Rscript figures/scripts/field_notes.R
python tools/reader/build.py
```

The print files and the web chapters are maintained separately. When changing a figure, also refresh the matching image in notebooks/images before rebuilding the reader. The [figure index](figures/README.md) explains how to regenerate the other figures.

## Editorial status and reuse

The English text includes machine-assisted translation of the earlier lectures using Tencent HY-MT1.5. The expanded edition awaits independent scientific and language review. When reporting an error, please give the chapter or section and the relevant expression, table or figure.

The [bibliography](source/zh/references.bib) and the source notes in the opening essays identify the literature. Illustrations taken from earlier notes and the Chapter 16 micrograph retain their respective rights. See the [image inventory](source/plates/README.md) before distributing or reusing third-party material. No blanket reuse licence is implied.

## Acknowledgments

I would like to thank ChatGPT and Gemini for their assistance with editing, explaining concepts, preparing figures, and writing code. During my MSc in Epidemiology at Imperial College London, I first attempted to write a book on the molecular epidemiology of pathogens. However, constraints on my time and energy prevented me from bringing it to completion. With the advent of AI, what once seemed a formidable undertaking has become remarkably straightforward. In all honesty, I have yet to read carefully through the entirety of these lecture notes, which have grown into what might reasonably be called a book. My own contribution was largely confined to outlining a few chapters and offering some rather modest suggestions along the way. As we enter 2027, I believe that the pace of advancement in artificial intelligence will continue to accelerate, yet humanity’s quest to explore the unknown will never cease. The detection of MERS-CoV in China once again in mid-December serves as a reminder that our struggle against deadly pathogens is far from over. There will always be a need for people willing to dedicate themselves to this endeavour, working tirelessly to safeguard the health of both animals and humans. It is precisely this shared commitment that lies at the heart of the One Health philosophy.

My deepest thanks go to my wife, **Jesmine Jiang**, for her patience, encouragement and support throughout the writing of this book.
