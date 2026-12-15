# Research Gap Discovery Skill (`research-gap-discovery`)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Validate Research Gap Skill](https://github.com/alimdrinku/research-gap-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/alimdrinku/research-gap-skill/actions/workflows/validate.yml)
[![Claude Code Plugin](https://img.shields.io/badge/Claude%20Code-Plugin%20Ready-blueviolet)](https://docs.anthropic.com/en/docs/claude-code)
[![ChatGPT Compatible](https://img.shields.io/badge/ChatGPT-Custom%20GPT%20Ready-10a37f)](chatgpt/custom-gpt-instructions.md)

Turn **Claude Code**, **Claude**, and **ChatGPT** into a **Principal Investigator (PI)** that synthesizes **5–20 research PDFs** to uncover **genuinely publishable research gaps**—with specialized domain lenses for **CS / AI / ML** and **Biomedical / Clinical Trials**.

> **Why this is different:** Most AI tools summarize papers one by one. `research-gap-discovery` extracts structured sections across all 5–20 PDFs, builds a cross-paper evidence matrix, diagnoses methodological contradictions, and outputs falsifiable paper blueprints.

---

## What It Generates

Feed it a folder of 5–20 PDFs (e.g., *"Analyze the 12 PDFs in ./papers and identify publishable research gaps"*) and receive a structured 6-module report ([see a full sample synthesis](examples/sample-gap-analysis.md)):

1. **Cross-Paper Evidence Matrix** — Side-by-side table mapping `[P1]`–`[Pn]` across methods, datasets/cohorts (`N`), endpoints, claimed results, and explicit limitations.
2. **What Has Been Solved (Consensus Frontier)** — Settled empirical findings replicated across multiple papers and validated baselines you must beat.
3. **What Remains Unsolved (Open Problems)** — Both author-acknowledged bottlenecks and unstated structural assumptions shared across the literature.
4. **Contradictory Findings & Methodological Clashes** — Where papers disagree (`[Px]` vs. `[Py]`) and why (dataset shift, metric divergence, confounder, or scale threshold).
5. **Missing Evaluations & Benchmark / Cohort Blind Spots** — Missing ablations, OOD tests, subgroup diversity, follow-up duration, or compute/cost parity.
6. **Novel Research Directions & Publishable Paper Blueprints** — Ranked research directions plus **3–4 concrete paper proposals** with working titles, target venues, falsifiable hypotheses, proposed methods, baselines, and decisive validation experiments.

---

## Specialized Domain Lenses Included

*   **CS / AI / ML Lens (`references/domain-lenses.md`):** Audits scaling vs. inference efficiency trade-offs, benchmark saturation/data contamination, weak baselines, multi-seed statistical variance, and sim-to-real deployment gaps.
*   **Biomedical & Clinical Trials Lens (`references/domain-lenses.md`):** Audits sample size (`N`), cohort demographic inclusion bias, surrogate biomarkers vs. hard clinical endpoints, follow-up durability, active comparator vs. placebo arms, and adverse event asymmetry.

---

## Installation

### Option 1: Claude Code (Plugin Marketplace — Recommended)
Run these two commands inside Claude Code:
```text
/plugin marketplace add alimdrinku/research-gap-skill
/plugin install research-gap-skill@alimdrinku-research-gap-skill
```

### Option 2: Claude Code / Codex CLI (Manual Global Skill)
```bash
git clone https://github.com/alimdrinku/research-gap-skill.git
cp -r research-gap-skill/skills/research-gap-discovery ~/.claude/skills/
```

### Option 3: ChatGPT (Custom GPT or Project)
1. Open **ChatGPT -> Explore GPTs -> Create** (or open a **ChatGPT Project**).
2. Paste the contents of [`chatgpt/custom-gpt-instructions.md`](chatgpt/custom-gpt-instructions.md) into the **Instructions** field.
3. Upload **5–20 PDFs** into a chat and ask: *"Synthesize these papers and identify publishable research gaps."*

---

## Usage Examples

```text
Analyze all PDFs in ./papers/ and generate a publishable research gap report in RESEARCH_GAPS.md.
```

```text
Synthesize these 10 clinical trial PDFs using the Biomedical/Clinical Trials lens and highlight contradictory outcomes and missing endpoints.
```

```text
Compare these 8 LLM reasoning papers, map every contradiction, and propose 3 NeurIPS-ready paper blueprints.
```

---

## How It Avoids "Lost-in-the-Middle" Syndrome

Dumping 15 raw PDFs into a prompt causes LLMs to forget middle papers and hallucinate metrics. `skills/research-gap-discovery/scripts/parse_papers.py` solves this before synthesis begins:
- **Zero Mandatory Dependencies:** Runs with pure Python 3.9+ out of the box, and automatically accelerates when `pymupdf` (`fitz`), `pypdf`, or `pdftotext` is installed.
- **Section-Prioritized Extraction:** Strips lengthy bibliography/reference pages and allocates token budget proportionally to **Abstract, Methods, Results, and Limitations/Discussion** across every `[P1]`–`[Pn]` paper.

---

## Repository Structure

```text
research-gap-skill/
├── .claude-plugin/
│   └── plugin.json                              # Claude Code 1-command plugin manifest
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   └── bug_report.md                        # Bug report template
│   └── workflows/
│       └── validate.yml                         # CI manifest & multi-PDF smoke test
├── skills/
│   └── research-gap-discovery/
│       ├── SKILL.md                             # Principal Investigator synthesis workflow
│       ├── scripts/
│       │   └── parse_papers.py                  # Multi-PDF section-prioritized extractor
│       └── references/
│           ├── gap-taxonomy.md                  # 6-lens contradiction & gap methodology
│           ├── domain-lenses.md                 # CS/AI & Biomedical/Clinical audit checklists
│           └── synthesis-template.md            # Standardized 6-module synthesis template
├── chatgpt/
│   └── custom-gpt-instructions.md               # Ready-to-paste ChatGPT / Custom GPT prompt
├── examples/
│   └── sample-gap-analysis.md                   # Realistic 6-paper synthesis example
├── CONTRIBUTING.md
├── LICENSE
└── README.md
```

---

## Author & License
Created by **Md Rinku Ali** ([@alimdrinku](https://github.com/alimdrinku)) · Released under the [MIT License](LICENSE).
