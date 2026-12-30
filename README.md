# Experimental Mathematics

A 60-chapter textbook project following `plan`. The book source is `book.tex`; each chapter lives in `chapters/chapter_NN.tex`, and its companion Python experiment lives in `codes/chapter_NN.py`.

## Build

From this directory, run `pdflatex -interaction=nonstopmode book.tex` twice to resolve the table of contents. The source uses standard LaTeX packages and the Python examples use the standard library.

Run an experiment from the project root with, for example:

```sh
python3 codes/chapter_01.py
```

Finite computational output is evidence about the tested cases only. Chapter claims still require mathematical justification, and approximate or randomized results need their stated error or sampling limitations.
