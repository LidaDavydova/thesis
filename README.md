# Master's thesis — LLM recommendations and self-assessment bias

Working repository for the thesis and its proposal.

## Documents

- `thesis-v2.tex` — current thesis. A thin main file (preamble, title page)
  that `\include`s `thesis-v2/abstract.tex` and `thesis-v2/chapter1..5.tex`.
- `proposal-v4.tex` — current proposal, same layout with `proposal-v4/section1..6.tex`.
- `pilot/` — the pilot study package; `pilot/README.md` documents the pipeline.
- `references.bib` — the only bibliography; `references/` holds the source PDFs.

Earlier drafts live in git history only.

## Build

```bash
latexmk -pdf thesis-v2.tex
latexmk -pdf proposal-v4.tex
```

Uses biblatex/IEEE with biber (plain `bibtex` fails). The tracked `.pdf` files
are the latest rendered results; build artefacts (`.aux`, `.log`, ...) are
git-ignored.
