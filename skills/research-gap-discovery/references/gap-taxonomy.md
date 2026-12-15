# Cross-Paper Research Gap & Contradiction Taxonomy

Use these six analytical lenses when synthesizing 5–20 papers. Never settle for vague "more research is needed" statements—every identified gap must point to concrete mechanisms, variables, or populations.

## 1. The Consensus Frontier (What Is Actually Solved)
- Identify claims replicated independently across **3 or more papers** (`[P1, P4, P7]`).
- Distinguish between **true architectural/biological breakthroughs** vs. **benchmark overfitting** where everyone tunes on the same dataset.

## 2. Explicit vs. Implicit Unsolved Problems
- **Explicit Gaps:** Limitations, failure modes, and future work directly acknowledged by authors in Discussion/Limitations sections.
- **Implicit (Blind-Spot) Gaps:** Assumptions shared silently by almost every paper in the corpus (e.g., all papers assume clean labels, single-turn interactions, homogeneous patient cohorts, or unlimited inference compute).

## 3. Contradictory Findings & Root-Cause Triangulation
When `[Pa]` and `[Pb]` report conflicting conclusions, classify the clash into one of four causes:
1. **Dataset / Cohort Shift:** Different data distributions, sample sizes, or demographic inclusion criteria.
2. **Metric / Endpoint Divergence:** Improvement on proxy metrics (e.g., BLEU, surrogate biomarkers) vs. degradation on real-world outcomes (e.g., human task completion, overall survival).
3. **Hyperparameter / Protocol Confounders:** Uncontrolled differences in compute budget, prompt tuning, dosage, or baseline strength.
4. **Scale / Threshold Phase Transitions:** Effects that reverse sign above/below a critical parameter count, sample size, or intervention duration.

## 4. Evaluation & Experimental Blind Spots
- Missing ablations (claiming a complex pipeline works without isolating which component drives the gain).
- Missing negative controls, adversarial/OOD robustness tests, or statistical uncertainty (error bars, confidence intervals, multi-seed variance).
- Real-world deployment bottlenecks (latency, memory, clinical workflow friction, cost per sample).

## 5. Idea Generation Rules (Publishability Filter)
Every proposed research direction or paper blueprint must pass the **3-Question Reviewer Test**:
- **Specificity:** Does it name a concrete mechanism, intervention, or mathematical formulation?
- **Falsifiability:** What experimental outcome would prove this hypothesis wrong?
- **Feasibility:** Can a PhD student or small lab execute this within 3–6 months using accessible datasets/baselines?
