# Report template

A LaTeX template for an analytical report: a cover, a page of document information, an executive
summary, one file per chapter, references, and appendices with the code that produced every number.
Its structure follows the scientific reports that consultants deliver to public agencies, so the same
template serves the MDC 4153 Data Project and the reports you will write at work.

## Two modes

The first block of `report.tex` chooses what the document is:

| Line in `report.tex` | What you get |
|---|---|
| `\ProjectModetrue` (as distributed) | The MDC 4153 Data Project: executive summary, analysis plan, Appendix A with answers #1 to #30, Appendix B with your code. Your replicate K is printed on the cover and at the foot of every page. |
| `\ProjectModefalse` | A professional report: executive summary, introduction, analysis plan, data, methods, results, discussion and recommendations, reproducibility, references, appendices. |

## Getting started

1. **Overleaf** (nothing to install): New Project, Upload Project, choose the zip of this folder.
   It compiles as it is.
   **On your computer**: a TeX distribution (MiKTeX or TeX Live) and Python with numpy and
   matplotlib. Compile with `latexmk -pdf report`, or with `pdflatex report`, `biber report`,
   `pdflatex report`, `pdflatex report`.
2. Fill in the block **Document information** at the top of `report.tex`: title, your name, the
   date, and for the project `\TheReplicate` (K, the day of the month of your birth).
3. Write in the files of `chapters/` and `appendices/`. Leave `config/` alone.
4. Replace every placeholder, the gray text in brackets. While any is left, a red box under the
   table of contents counts them.

## Files

```
report.tex                    main file: mode, document information, list of chapters
config/preamble.tex           layout, headings, headers and footers, code style, bibliography
config/frontmatter.tex        cover, document information, table of contents
chapters/01_ExecutiveSummary.tex   two pages at most, measured on every run
chapters/02_Introduction.tex       professional mode
chapters/03_AnalysisPlan.tex       both modes
chapters/04_Data.tex ... chapters/08_Reproducibility.tex   professional mode
appendices/ProjectAnswers.tex project mode: one heading per answer, one marker per lettered part
appendices/SourceCode.tex     your code and the logs of its runs, printed from the files
examples/examples.tex         how to write a number, an equation, a figure, a table, code (delete it)
code/example_numbers.py       example script: computes numbers, writes macros, a log, a figure
generated/                    what the scripts write: numbers.tex, logs
figures/                      figures, as PDF or PNG
References.bib                the works you cite, in BibTeX format
```

## The MDC 4153 Data Project

Section 1.5 of the project document asks for one PDF, in this order, and the template builds it in
that order:

1. **The executive report**, two pages at most: `chapters/01_ExecutiveSummary.tex`. Its comments list
   the six items of Section 2.7 and where each one goes. If it runs past two pages, a red box under the
   table of contents says so.
2. **The analysis plan**, half a page: `chapters/03_AnalysisPlan.tex`. For each step, say what it is
   for and why it comes where it does.
3. **The answers #1 to #30**: `appendices/ProjectAnswers.tex` has a heading for each answer and a
   marker for each lettered part, in the order of the project document. It opens with four
   statements: your K, that you ran the listings as printed, where your code is, and your use of AI.
4. **Your figures**: the listings save `project_fig1.png` to `project_fig7.png` where you run your
   program. Copy them into `figures/` and they appear in the answers that use them; write each
   caption (what the figure shows, and on which records).
5. **Your code**: `appendices/SourceCode.tex` prints the code you wrote from the files themselves.
   Put your files in `code/` and replace the example.

Submit `report.pdf` through ALICE.

## Habits worth keeping at work

- **No number typed by hand.** A script computes each result and writes it as a macro in
  `generated/numbers.tex`; the text prints the macro. When the data change, you rerun the script and
  every number in the report follows. `code/example_numbers.py` shows the pattern in 90 lines.
- **The code that ran is the code you print.** Appendices use `\lstinputlisting` on the files
  themselves, never pasted copies.
- **Versions.** Raise `\TheVersion` and add a row to `\TheRevisionHistory` for every release.
  A reader holding two printouts can tell which is current from the footer of any page.
- **The executive summary decides.** Write it last, keep it to two pages, lead with the answer,
  give every finding a number, and say what the data cannot support.
- **Citations.** Add the BibTeX entry of each work to `References.bib` and cite it with
  `\cite{key}`; only cited works are listed. To change the style, edit `style=numeric` in
  `config/preamble.tex` (for example `style=authoryear`).
- **Your organization.** Set `\TheOrganization`, `\TheLogo` (a PDF or PNG in `figures/`), and,
  when the content is restricted, `\TheClassification` (printed at the center of every footer).
