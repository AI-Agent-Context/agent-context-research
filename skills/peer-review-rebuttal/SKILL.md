---
name: peer-review-rebuttal
description: >-
  Simulate rigorous academic peer review (strengths, weaknesses, questions,
  scores) or draft structured, evidence-backed author rebuttals to reviewer
  comments. Use for pre-submission stress testing or conference/journal rebuttal.
---

# Skill: peer-review-rebuttal

Use this skill in one of two modes depending on the user's request.

## Mode A — Simulated Peer Review (Pre-Submission Stress Test)

Evaluate the manuscript objectively from the perspective of a rigorous domain reviewer (NeurIPS/ICML/IEEE/ACM caliber):
1. **Summary**: Neutral 3–5 sentence summary of the problem, approach, and main findings.
2. **Strengths**: Concrete methodological, theoretical, or empirical merits.
3. **Weaknesses & Major Concerns**:
   - Missing baselines, weak ablations, unfair experimental comparisons, or statistical significance gaps.
   - Unjustified assumptions, missing edge cases, or overclaimed conclusions.
   - Reproducibility gaps (hyperparameters, compute budget, dataset splits).
4. **Minor Issues & Clarity**: Notation slips, figure readability, citation formatting.
5. **Questions for Authors**: Specific clarifying questions that would shift the score if answered.
6. **Prioritized Action Plan**: Concrete edits ranked by impact (Must-Fix before submission vs. Nice-to-Have).

## Mode B — Author Rebuttal Drafting

When responding to real reviewer feedback:
1. **Deconstruct Every Comment**: Number each reviewer point (`R1-Q1`, `R1-W1`, ...) and classify it (Clarification, Missing Experiment, Scope/Limitation, Misunderstanding).
2. **Anchor to Real Evidence**: Every rebuttal claim must reference actual manuscript sections, verified numbers, newly run experiments, or verified citations. Never promise unverified numbers or fabricate results.
3. **Tone & Structure**:
   - Open respectfully, thanking reviewers concisely without sycophancy.
   - Lead each point with a direct answer, then cite evidence/changes made to the manuscript (`"We updated Section X..."`).
   - Respect strict character/page limits when specified by the venue.
