# Principal Investigator Research Gap Synthesis: `Test-Time Compute & Reasoning Scaling in LLMs`

> **Corpus Size:** 6 Papers (`[P1]`–`[P6]`)  
> **Primary Domain Lens:** CS / AI / ML  
> **Temporal Span:** 2024 – 2026  

---

## 1. Cross-Paper Evidence Matrix
| ID | Short Title & Year | Core Method / Intervention | Dataset / Cohort (`N`) | Primary Metric / Endpoint | Key Claimed Result | Explicit Limitation |
|---|---|---|---|---|---|---|
| `[P1]` | *Scaling Test-Time Compute* (2024) | Verifier-guided tree search + revision | MATH-500, AIME | Pass@1 accuracy | 4x smaller model beats 14x larger base model | High token latency (15x–40x tokens) |
| `[P2]` | *R1-Style RL Reasoning* (2025) | Outcome-based RL (GRPO) without process labels | AIME, LiveCodeBench, GPQA | Pass@1, reasoning length | Emergent self-reflection & backtracking | Overthinking on simple queries; reward hacking |
| `[P3]` | *Overthinking Tax in Reasoning LLMs* (2025) | Token-budget truncation & early-exit probes | GSM8K, MMLU-Pro, TruthfulQA | Accuracy per 1k tokens | 62% of reasoning tokens on easy tasks are redundant | Heuristic thresholds degrade hard-problem accuracy |
| `[P4]` | *PRM800K-Next Process Verifiers* (2025) | Step-level Process Reward Models (PRMs) | MATH, OlympiadBench | Best-of-N accuracy | Step verification outperforms outcome RM by +6.4% | Annotation cost; PRM fails on open-ended domains |
| `[P5]` | *Reasoning Under Distribution Shift* (2026) | Perturbed symbolic & noisy-premise benchmarks | Perturbed-AIME, NoisyGSM | Robustness drop (`Δ Acc`) | Long CoT amplifies early premise hallucinations | Evaluated only on math/logic tasks |
| `[P6]` | *Multilingual Reasoning Collapse* (2026) | Cross-lingual CoT evaluation across 18 languages | MGSM, Multilingual-GPQA | Cross-lingual Pass@1 gap | Reasoning gains drop 28% in low-resource languages | No training-time mitigation proposed |

---

## 2. What Has Been Solved (Consensus Frontier)
- **Outcome RL reliably induces self-correction without step-level human labels:** Independently confirmed across `[P1, P2, P4]`, reinforcement learning with verifiable final answers produces emergent backtracking and hypothesis testing.
- **Test-time compute trades inference FLOPs for parameter count on verifiable domains:** `[P1, P2, P4]` establish that search or extended Chain-of-Thought (CoT) allows 7B–14B models to match frontier dense models on math and code.

---

## 3. What Remains Unsolved (Open Problems)
### A. Author-Acknowledged Bottlenecks
- **The "Overthinking Tax" on Trivial Inputs (`[P2, P3]`):** Models burn thousands of verification tokens on 1-step questions because they lack calibrated metacognitive stopping criteria.
- **Non-Verifiable & Open-Ended Domains (`[P1, P4]`):** Process and outcome verifiers break down in scientific hypothesis generation, clinical reasoning, and legal synthesis where ground-truth regex checks do not exist.

### B. Structural Blind Spots (Unstated Assumptions)
- **Clean-Premise Assumption (`[P1, P2, P4, P5]`):** Almost all reasoning benchmarks assume well-posed, contradiction-free prompts; `[P5]` shows extended CoT actually *worsens* hallucination when premises contain subtle noise.

---

## 4. Contradictory Findings & Methodological Clashes
| Clash Topic | Side A Claim & Citation | Side B Claim & Citation | Root-Cause Diagnosis |
|---|---|---|---|
| **Value of Step-Level Process Reward Models (PRMs)** | PRMs significantly outperform outcome-only RL on competition math (`[P4]`). | Outcome-only RL matches or beats PRMs while avoiding reward hacking (`[P2]`). | **Confounder & Scale:** `[P4]` uses fixed generator weights with Best-of-N reranking, whereas `[P2]` updates policy weights online where PRM distribution shift causes reward hacking. |
| **Effect of Longer CoT on Reliability** | Longer reasoning chains monotonically improve accuracy on hard problems (`[P1, P2]`). | Longer chains increase error compounding when prompts have noisy premises (`[P5]`). | **Dataset Shift:** `[P1, P2]` evaluate on clean competition benchmarks, while `[P5]` introduces adversarial premise perturbations. |

---

## 5. Missing Evaluations & Benchmark Blind Spots
- **Wall-Clock Latency & Energy Parity (`[P1, P2, P4]`):** Comparisons match *model parameters* rather than *total inference FLOPs / dollar cost*, obscuring whether a larger non-reasoning model is cheaper and faster at equal accuracy.
- **Non-English & Code-Switched Reasoning (`[P6]`):** 5 of 6 papers evaluate exclusively in English (`[P1–P5]`), missing severe reasoning collapse in non-Latin scripts.
- **Adversarial / Noisy Premise Abstention (`[P5]`):** None of `[P1–P4]` measure whether reasoning models can detect unanswerable or contradictory premises and abstain early.

---

## 6. Novel Research Directions & Publishable Paper Blueprints

### Ranked Research Directions
1. **[High Impact / High Feasibility]** *Premise-Audit Before Search:* Lightweight pre-reasoning consistency verification to prevent CoT hallucination amplification on noisy inputs (`[P2, P5]`).
2. **[High Impact / Medium Feasibility]** *Compute-Optimal Adaptive Stopping via Value-of-Information Probes:* Dynamically halting CoT when marginal token entropy stabilizes (`[P1, P3]`).
3. **[Moonshot / Paradigm Shift]** *Rubric-Synthesized Verifiers for Non-Verifiable Clinical & Scientific Reasoning (`[P2, P4]`).*

---

#### Paper Blueprint 1: *Verify Before You Think: Premise-Gated Reinforcement Learning for Noisy Reasoning*
- **Target Venue Tier:** NeurIPS / ICLR
- **Gap Addressed:** Resolves the contradiction between `[P2]` and `[P5]` where long CoT improves clean math accuracy but amplifies hallucinations on flawed premises.
- **Core Falsifiable Hypothesis:** Training a reasoning policy with a two-stage reward (explicit premise-consistency check prior to derivation + final answer accuracy) will reduce false-premise hallucination by >35% on `Perturbed-AIME` and `NoisyGSM` without hurting clean `AIME` Pass@1.
- **Proposed Methodology:** Augment GRPO rollouts with synthetic contradictory/underspecified prompt variants; reward early `[PREMISE_CONFLICT]` abstention when constraints are inconsistent, and penalize multi-thousand-token derivations on impossible premises.
- **Datasets / Cohorts & Baselines:** `AIME-24/25`, `Perturbed-AIME` (`[P5]`), `NoisyGSM`, and `FalsePremise-QA`; compare against standard GRPO (`[P2]`) and token-budget truncation (`[P3]`).
- **Key Ablation / Validation Experiment:** Measure accuracy and average token consumption across varying noise ratios (0%, 10%, 25%, 50% corrupted premises) at matched total inference FLOPs.
