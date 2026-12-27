# Molecular Epidemiology of Pathogens: An Evolutionary Biology Approach

[中文说明](README.zh-CN.md) · [Chinese textbook](books/Pathogen-Evolution-zh.pdf) · [English first edition](books/Pathogen-Evolution-en.pdf) · [Chapter notebooks](notebooks/README.md) · [Figure sources](figures/README.md)

**Xihao Cao · Gemini**  
First Edition · 2026-12-07

College of Preventive Veterinary Medicine  
China Agricultural University

How much change can two identical sequences conceal? Why can a well-supported branch have a poorly estimated age? This textbook connects the biology of inheritance to probability models and tree inference. A four-specimen moss alignment runs through several examples so that readers can check a result by hand and then reproduce it with code.

## Read the book

Download the repository, extract it and open [docs/index.html](docs/index.html) in a current browser. The complete reader is contained in that file. GitHub's source viewer displays the file as code. The published GitHub Pages version opens as a book.

The chapter menu begins with Chapter 1. Select the book title to return to the biological and mathematical foundations. The language button keeps the current chapter. Use the section menu and full-text search, enlarge a figure, copy an example or reveal an answer after solving a problem. Six interactive plots cover drift, JC69 correction, clock dating, RF distance, standardization and diversity. The browser calculates these examples locally and displays R code for use in RStudio.

The Chinese first edition has 333 pages. The full English edition has 399 pages. Both cover the biological and mathematical foundations, 18 chapters, 96 numbered sections, 87 chapter exercises with worked solutions, integrated problems and three appendices. Each edition contains 106 figures and 110 tables. The 512 displayed equations and equation groups appear alongside the arguments that use them.

The English translation was prepared with machine assistance, including Tencent HY-MT1.5. The numerical notation and chapter structure were checked against the source. This edition has yet to receive an independent line-by-line scientific review. Please include the chapter, equation or figure number when reporting a discrepancy.

## Study materials

| Resource | Contents |
|---|---|
| [R Markdown](notebooks/README.md) | Editable chapters in both languages, with local images and a runnable base R example in each numbered chapter |
| [Examples](examples) | 18 short R scripts, one per chapter |
| [Exercises in English](exercises/en) · [中文习题](exercises/zh) | Questions organized by chapter |
| [Solutions in English](solutions/en) · [中文解答](solutions/zh) | Worked answers, numbered to match the questions |
| [Figures](figures/README.md) | 58 standalone illustrations and 48 inline diagrams per language, plus 18 supplementary plots |
| [Teaching data and labs](source/zh/lab) | Original teaching scripts and tables. The [quartet data](source/zh/quartet.fasta) and [worked calculation](source/zh/quartet_lab.py) are also included. |
| [Chinese source](source/zh) · [English source](source/en) | XeLaTeX sources and references |
| [Reader tools](tools/reader) | Web layout, controls and chapter refresh utility |

## Reproduce an example

The numerical checks for the original teaching examples use only the Python standard library. Run these commands from the repository root.

```sh
python source/zh/check_examples.py
python source/zh/quartet_lab.py
```

To regenerate the standalone figures, install Python 3.10 or later and a CJK font such as Noto Sans CJK SC. Run the commands below. The output is written to `build/figures/`, separate from the book files.

```sh
python -m pip install -r requirements.txt
python tools/figures.py
```

See [the notebook guide](notebooks/README.md) for RStudio, rebuilding a chapter and publishing the reader. For print builds, follow the [Chinese instructions](source/zh/README.md) or the [English instructions](source/en/README.md). The published PDFs are included for reading without a TeX installation.

## Sources and reuse

The textbook bibliography and [BibTeX records](source/zh/references.bib) identify the scientific sources. Many plots use simulated or simplified examples to illustrate a mathematical relationship. Read the caption before reusing a value. The supplied micrograph used in Chapter 16 retains its original attribution and rights. No blanket license for redistribution of the text, code or third-party material is granted here.

## Acknowledgments

I would like to thank ChatGPT and Gemini for their assistance with editing, explaining concepts, preparing figures, and writing code. During my MSc in Epidemiology at Imperial College London, I first attempted to write a book on the molecular epidemiology of pathogens. However, constraints on my time and energy prevented me from bringing it to completion. With the advent of AI, what once seemed a formidable undertaking has become remarkably straightforward. In all honesty, I have yet to read carefully through the entirety of these lecture notes, which have grown into what might reasonably be called a book. My own contribution was largely confined to outlining a few chapters and offering some rather modest suggestions along the way. As we enter 2027, I believe that the pace of advancement in artificial intelligence will continue to accelerate, yet humanity’s quest to explore the unknown will never cease. The detection of MERS-CoV in China once again in mid-December serves as a reminder that our struggle against deadly pathogens is far from over. There will always be a need for people willing to dedicate themselves to this endeavour, working tirelessly to safeguard the health of both animals and humans. It is precisely this shared commitment that lies at the heart of the One Health philosophy.

My deepest thanks go to my wife, **Jesmine Jiang**, for her patience, encouragement and support throughout the writing of this book.
