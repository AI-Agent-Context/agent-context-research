---
name: paper-storyline-outline
description: >-
  Structure a research paper from raw ideas, experimental logs, or literature
  notes into a venue-ready IMRAD outline with a Claims-Evidence Matrix and
  notation table. Use when planning or structuring a paper before drafting.
---

# Skill: paper-storyline-outline

Use this skill to transform research ideas, experimental results, and literature synthesis into a cohesive academic paper architecture before drafting LaTeX sections.

Follow `GLOBAL_WORKING_CONTEXT.md` and `RESEARCH_CONTEXT.md`. Maintain scholarly objectivity and distinguish empirical observations from theoretical guarantees.

## Phase 1 — Target Venue & Contribution Positioning

1. **Clarify Target Venue & Format**: Identify the venue (e.g., NeurIPS, ICML, ICLR, IEEE, ACM, Nature) and page/formatting constraints.
2. **Problem Statement**: Articulate the specific technical or scientific problem, why it matters, and why existing methods fall short.
3. **Novelty & Contributions (3–4 Bullets)**: Draft concrete, falsifiable contribution claims. Avoid hype words ("revolutionary", "game-changing", "groundbreaking").

## Phase 2 — Claims-Evidence Matrix

Construct a mapping table before writing prose so no unsupported claim enters the manuscript:

| Claim ID | Claim Statement | Type (Theoretical / Empirical / Architectural) | Supporting Evidence (Theorem, Table, Figure, or Verified Citation) | Status |
| :--- | :--- | :--- | :--- | :--- |

Flag any claim with missing evidence (`GAP`) so experiments or derivations are planned before drafting.

## Phase 3 — Mathematical Notation Table

Define all core symbols upfront to guarantee consistency across sections:

| Symbol | Domain / Type | Meaning | First Introduced |
| :--- | :--- | :--- | :--- |

Follow standard conventions: scalars in italics (`x`), vectors in lowercase bold (`\mathbf{x}`), matrices in uppercase bold (`\mathbf{X}`), sets in calligraphic/blackboard (`\mathcal{X}`, `\mathbb{R}`).

## Phase 4 — Section-by-Section IMRAD Blueprint

Produce a structured outline specifying per-section goals, paragraph beats, planned figures/tables, and target word/page budget:
1. **Title & Abstract**: Context, problem, key insight, method summary, quantitative highlights.
2. **Introduction**: Motivation -> Gap/Challenge -> Core Insight -> Contributions list.
3. **Related Work**: Thematic grouping (not a chronological laundry list) clearly delineating prior art from this work.
4. **Methodology / Problem Formulation**: Formal definitions, assumptions, algorithm/architecture, complexity/theoretical properties.
5. **Experiments & Evaluation**: Research questions (RQs), baselines, datasets, metrics, ablations, error bars/significance.
6. **Discussion, Limitations & Conclusion**: Honest scope boundaries, failure modes, ethical/broader impact if applicable.
