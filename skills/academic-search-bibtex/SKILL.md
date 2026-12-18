---
name: academic-search-bibtex
description: >-
  Search verified academic literature and resolve or validate real BibTeX entries
  from arXiv, Crossref, and Semantic Scholar. Use whenever finding papers,
  adding citations, or verifying a .bib bibliography file.
---

# Skill: academic-search-bibtex

Use this skill whenever searching for academic papers, obtaining verified BibTeX entries, or auditing a `.bib` file against live scholarly databases. Never invent or guess BibTeX entries from memory.

## Bundled Script

Execute [lookup_paper.py](./scripts/lookup_paper.py) with Python 3.8+ (uses standard library only, no third-party dependencies).
The default `--target codex` install places the bundled script at `.agents/skills/academic-search-bibtex/scripts/lookup_paper.py`. With `--target portable`, use `skills/academic-search-bibtex/scripts/lookup_paper.py`:

1. **Search across arXiv, Crossref, and Semantic Scholar (with BibTeX)**:
   ```powershell
   python .agents/skills/academic-search-bibtex/scripts/lookup_paper.py search "query terms" --source all --limit 5 --bibtex
   ```
2. **Resolve an exact DOI to verified metadata + official Crossref BibTeX**:
   ```powershell
   python .agents/skills/academic-search-bibtex/scripts/lookup_paper.py doi "10.1145/3292500.3330919"
   ```
3. **Resolve an exact arXiv ID**:
   ```powershell
   python .agents/skills/academic-search-bibtex/scripts/lookup_paper.py arxiv "1706.03762"
   ```
4. **Verify an existing `.bib` file**:
   ```powershell
   python .agents/skills/academic-search-bibtex/scripts/lookup_paper.py verify-bib references.bib
   ```

## Workflow

1. **Search or Resolve First**: Run `lookup_paper.py` before citing any work. Note that network calls may require running outside a restricted sandbox if network access is blocked.
2. **Inspect Returned Metadata**: Confirm title, complete author list, year, venue, and DOI/arXiv ID match the intended work.
3. **Insert Clean BibTeX**: Add the verified BibTeX entry to the project `.bib` file with consistent citekey naming (e.g., `authorYearKeyword`). Avoid duplicate keys.
4. **Verify Before Finalizing**: Run `verify-bib` on the `.bib` file and fix or flag any `MISMATCH` or `UNVERIFIED` entries explicitly to the user.
