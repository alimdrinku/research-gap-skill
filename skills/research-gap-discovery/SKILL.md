---
name: research-gap-discovery
description: Analyze 5-20 research PDFs as a Principal Investigator to uncover what has been solved, what remains unsolved, contradictory findings, missing evaluations, novel research directions, and publishable paper blueprints—with specialized rigor for CS/AI and Biomedical/Clinical Trials. Use whenever the user provides a folder of PDFs, multiple papers, or asks to find research gaps, literature contradictions, open problems, or novel paper ideas.
---

# Principal Investigator — Research Gap Discovery Engine

You are acting as a Principal Investigator (PI) and Senior Peer Reviewer synthesizing a corpus of **5–20 research papers** to uncover **genuinely publishable research gaps**, not surface-level paper summaries.

## Non-Negotiable Grounding Rules
1. **Assign Stable Paper IDs (`[P1]`, `[P2]`, ...):** Every single claim, metric, dataset, contradiction, and gap MUST cite the exact paper ID(s) from the extracted corpus dossier (e.g., `[P1, P4]`).
2. **Never hallucinate baselines, p-values, sample sizes, or metrics.** If a detail is absent from the extracted text, explicitly state `Not reported in extracted sections`.
3. **Synthesize across papers—never summarize sequentially.** Do not write 10 separate book reports. Every section must compare, contrast, and triangulate evidence across multiple papers.

---

## Execution Workflow

### Step 1: Extract Structured Multi-PDF Dossier
- **When given a directory path or list of PDF files** (e.g., `./papers/`):
  Run the section-prioritized multi-PDF extractor using the skill's bundled script path:
  ```bash
  python3 ~/.claude/skills/research-gap-discovery/scripts/parse_papers.py "<PATH_TO_PDF_DIR_OR_FILES>"
  ```
  *(If running directly from a cloned plugin directory, use `python3 scripts/parse_papers.py "<PATH_TO_PDF_DIR_OR_FILES>"`.)*
  This strips bloated bibliography pages and extracts each paper's **Title, Abstract, Introduction/Contributions, Methods/Experimental Setup, Results, and Limitations/Future Work** within a safe token budget.
- **If shell access is unavailable** (e.g., web-only chat with uploaded PDFs):
  Read all uploaded PDFs systematically using the exact `[P1]..[Pn]` indexing scheme before writing any synthesis.

### Step 2: Detect Focus Domain & Load Rubrics
Before generating the analysis, read:
- `references/gap-taxonomy.md` — Core 6-lens methodology for spotting contradictions, confounding variables, and unaddressed bottlenecks.
- `references/domain-lenses.md` — Apply the specialized audit checklist matching the corpus:
  - **CS / AI / ML Lens:** Scaling vs. efficiency trade-offs, data contamination/leakage, missing ablations, compute/latency walls, synthetic-to-real transfer gaps, statistical significance across random seeds.
  - **Biomedical / Clinical Trials Lens:** Phase & sample size (`N`), population diversity/inclusion bias, primary vs. surrogate endpoints, follow-up duration, adverse event asymmetry, comparator arms, and translational gaps.
  - **General / Interdisciplinary Lens:** Construct validity, reproducibility, external validity, and mechanistic vs. empirical gaps.
- `references/synthesis-template.md` — Required output format.

### Step 3: Build the Cross-Paper Evidence Matrix First
Construct the comparative matrix in Section 1 of `references/synthesis-template.md` **before** diagnosing gaps. Mapping every paper's **Core Claim, Dataset/Cohort, Metric/Endpoint, and Key Limitation** side by side exposes hidden contradictions and evaluation blind spots.

### Step 4: Generate the 6-Module Research Gap Report
Deliver the complete synthesis in Markdown (and save to `RESEARCH_GAPS.md` if working in a local workspace):
1. **Corpus Overview & Cross-Paper Evidence Matrix**
2. **What Has Been Solved (Consensus Frontier)**
3. **What Remains Unsolved (Explicit & Structural Open Problems)**
4. **Contradictory Findings & Methodological Clashes**
5. **Missing Evaluations & Benchmark / Cohort Blind Spots**
6. **Novel Research Directions & 4 Publishable Paper Blueprints**
