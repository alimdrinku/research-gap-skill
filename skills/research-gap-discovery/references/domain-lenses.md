# Domain-Specific Research Audit Lenses

Automatically apply the matching domain lens based on the uploaded PDFs (or combine both for Biomedical AI / Clinical ML papers).

---

## Lens A: Computer Science, AI & Machine Learning Papers
When auditing CS/AI/ML literature, explicitly check for:
1. **Scaling vs. Efficiency Paradox:** Do gains rely on 10x–100x compute/tokens without Pareto-frontier improvements in latency, FLOPs, or memory?
2. **Data Contamination & Benchmark Saturation:** Are models evaluated on static public benchmarks (`GSM8K`, `MMLU`, `ImageNet`, `HumanEval`) vulnerable to train-test leakage, without fresh temporal or out-of-distribution splits?
3. **Weak or Outdated Baselines:** Do authors compare their tuned method against untuned or older baselines while omitting strong simple baselines (e.g., retrieval, ensembling, or standard fine-tuning)?
4. **Missing Statistical Rigor:** Are results single-seed point estimates without standard deviations, p-values, or compute-matched comparisons?
5. **Sim-to-Real / Lab-to-Production Gap:** Does the paper ignore noisy inputs, long-tail edge cases, human-in-the-loop latency, or safety/alignment regressions?

---

## Lens B: Biomedical, Healthcare & Clinical Trials Papers
When auditing biomedical, life sciences, or clinical trial literature, explicitly check for:
1. **Cohort & External Validity Bias:** Check sample size (`N`), age/sex/ancestry representation, single-center vs. multi-center design, and strict exclusion criteria that omit real-world comorbidities.
2. **Surrogate vs. Hard Clinical Endpoints:** Flag trials relying on short-term biomarkers or imaging proxies rather than morbidity, mortality, quality of life, or durable remission.
3. **Follow-Up Duration & Durability:** Note whether short observation windows (e.g., 8–12 weeks) hide rebound effects, resistance mechanisms, or late-onset toxicity.
4. **Comparator & Standard-of-Care Gaps:** Check whether interventions were tested only against placebo rather than active best-in-class standard of care, or lacked head-to-head dose-response arms.
5. **Adverse Event Asymmetry & Subgroup Heterogeneity:** Look for underpowered subgroup analyses, high dropout/attrition rates, or unaddressed mechanistic heterogeneity across disease subtypes.
