---
name: latex-paper-drafting
description: >-
  Draft modular LaTeX research paper sections, equations, booktabs tables, and
  bibliographies with clean syntax and local compilation checks. Use when
  writing or editing .tex manuscript files.
---

# Skill: latex-paper-drafting

Use this skill when drafting, structuring, or editing LaTeX academic manuscripts (`main.tex`, `sections/*.tex`, `references.bib`).

Follow `RESEARCH_CONTEXT.md` and consult [latex_style_checklist.md](./references/latex_style_checklist.md) for formatting standards.

## Phase 1 — Modular Workspace Setup

Organize multi-section manuscripts cleanly to prevent context bloat and merge conflicts:
- `main.tex`: Root document (`\documentclass`, packages, title/authors, `\input{sections/...}`, `\bibliography{references}`).
- `sections/`: Modular section files (`01_introduction.tex`, `02_related_work.tex`, `03_methodology.tex`, `04_experiments.tex`, `05_conclusion.tex`).
- `references.bib`: Verified BibTeX database populated via `academic-search-bibtex`.
- `figures/` or `assets/images/`: Vector PDF/PNG figures.

## Phase 2 — Grounded Section Drafting

1. **Follow Approved Outline & Notation**: Match the Claims-Evidence Matrix and symbol table from `paper-storyline-outline`. Define every symbol upon first appearance.
2. **Verify Every Citation Key**: Before inserting `\cite{}`, `\citep{}`, or `\citet{}`, confirm the key exists in `references.bib` (or resolve it via `academic-search-bibtex`). Never invent citekeys.
3. **Clean Tables & Figures**:
   - Use `booktabs` (`\toprule`, `\midrule`, `\bottomrule`) with zero vertical rules (`|`).
   - Write self-contained captions explaining what is shown, metrics, and key takeaways.
   - Bold best results consistently and report standard deviations/confidence intervals when available.
4. **Scholarly Prose**: Keep topic sentences clear, use precise terminology, and avoid marketing superlatives.

## Phase 3 — Compilation & Diagnostics

Check whether a LaTeX toolchain (`latexmk`, `pdflatex`, `xelatex`, `bibtex`, `biber`) is installed before running compilation:
```powershell
Get-Command latexmk, pdflatex, bibtex -ErrorAction SilentlyContinue
```
- If available, compile (`latexmk -pdf -interaction=nonstopmode main.tex` or `pdflatex` + `bibtex` + `pdflatex` x2), inspect `.log` for undefined references (`??`), overfull `\hbox` warnings, or syntax errors, and fix them iteratively.
- If no local LaTeX compiler is installed, perform static syntax, brace-balance, environment-matching, and citekey-consistency checks, and inform the user clearly that local PDF compilation was skipped due to missing TeX toolchain.
