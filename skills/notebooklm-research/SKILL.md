---
name: notebooklm-research
description: >-
  Coordinate Google NotebookLM (via gemini-notebook-mcp tools or nlm CLI) as a
  grounded external knowledge base for academic research papers. Use when
  ingesting papers, running deep research, querying sources with citations, or
  generating study/presentation artifacts from NotebookLM.
---

# Skill: notebooklm-research

Use this skill to pair Google NotebookLM (`gemini-notebook-mcp` MCP tools or `python -m notebooklm_tools.cli.main`) with the local academic writing pipeline.

## Execution Surface Note (Windows)

- Prefer the NotebookLM MCP tools (`nlm` server: `notebook_list`, `notebook_create`, `source_add`, `notebook_query`, `research_start`, `studio_create`, `usage_get`, etc.) whenever loaded in the session.
- When invoking the CLI fallback on Windows, run:
  ```powershell
  python -m notebooklm_tools.cli.main <command>
  ```
  *(Use `python -m notebooklm_tools.cli.main` directly if `nlm.exe` is blocked by Windows Application Control policies.)*

## Authentication Gate

Before first use or when session errors occur, verify auth:
```powershell
python -m notebooklm_tools.cli.main login --check
```
If unauthenticated or expired, instruct the user to run:
```powershell
python -m notebooklm_tools.cli.main login
```
to complete the one-time Chrome login and cookie capture.

## Research Paper Pipeline with NotebookLM

1. **Create a Dedicated Paper Notebook**:
   - Create or select one notebook per research project/paper (`notebook_create` / `notebook_list`) and optionally set a short alias (`alias`).
2. **Ingest Grounded Sources**:
   - Add arXiv URLs, publisher links, local Markdown/PDF exports, Google Drive docs, or lecture videos via `source_add`.
   - Use `research_start` (deep web/Drive research) to discover additional primary sources and import approved results into the notebook.
3. **Zero-Bloat Literature Querying**:
   - Query the corpus using `notebook_query` with focused prompts (e.g., comparing baseline assumptions, extracting dataset metrics, checking limitations across papers).
   - Cross-check any factual or citation details with `academic-search-bibtex` (`lookup_paper.py`) before inserting `\cite{}` into LaTeX.
4. **Synthesize into Workspace Artifacts**:
   - Feed verified findings from NotebookLM into `literature-review` (comparison matrix) and `paper-storyline-outline` (Claims-Evidence Matrix).
5. **Studio Outputs (Ask Before Generating)**:
   - Before calling `studio_create` (Audio Overview, slide deck, report, mind map, infographic) or any `delete` operation, explicitly confirm with the user and check `usage_get` if quota matters.
