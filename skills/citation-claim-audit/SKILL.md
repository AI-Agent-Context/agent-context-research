---
name: citation-claim-audit
description: >-
  Audit an academic manuscript and .bib file for hallucinated citations,
  missing or unused BibTeX keys, unsupported claims, and mathematical notation
  inconsistencies. Use before finalizing or submitting a paper.
---

# Skill: citation-claim-audit

Use this skill to perform a strict, adversarial verification pass over a manuscript (`.tex` or `.md`) and its bibliography (`.bib`).

## Audit Checklist

1. **Cross-Reference `.tex` Keys vs. `.bib` Entries**:
   - Extract every `\cite...{key1,key2}` reference across all `.tex` files.
   - Report any cited key missing from `.bib` (`MISSING_IN_BIB`) and any unused entry in `.bib` (`UNUSED_IN_BIB`).
2. **External Citation Grounding**:
   - Run `academic-search-bibtex`'s `lookup_paper.py verify-bib <file.bib>` to verify DOIs, arXiv IDs, and titles against Crossref/arXiv.
   - Flag any `MISMATCH`, `UNVERIFIED`, or `ERROR` entry explicitly. Never silently rewrite or guess metadata.
3. **Claims-to-Evidence Traceability**:
   - Audit every quantitative or causal claim in Abstract, Introduction, and Conclusion against Results tables, figures, proofs, or cited literature.
   - Flag empirical findings phrased as unconditional theoretical guarantees.
   - Flag promotional buzzwords ("revolutionary", "groundbreaking", "unprecedented").
4. **Notation & LaTeX Consistency**:
   - Verify symbols used in equations match the notation table and are defined at first use.
   - Check `\ref{}` / `\eqref{}` targets exist as `\label{}` in the manuscript.

## Output Format

Deliver a concise audit report directly in chat listing:
- **Citation Integrity**: Counts of verified, mismatched, unverified, missing, and unused keys.
- **Claim & Evidence Gaps**: Specific lines/sections requiring stronger evidence or toned-down phrasing.
- **Notation & Cross-Ref Issues**: Any undefined labels, symbol collisions, or formatting defects.
