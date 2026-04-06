# Resources Catalog: Reasoning Trace Robustness

## Summary
This document catalogs the papers, datasets, and code repositories gathered for the investigation of reasoning trace length as a proxy for LLM robustness.

## Papers
Total papers downloaded: 6

| Title | Authors | Year | File | Key Info |
|-------|---------|------|------|----------|
| Beyond What Seems Necessary | Xue et al. | 2026 | `papers/2026_Beyond_What_Seems_Necessary...` | OOD gains from scaling reasoning length. |
| ShorterBetter | Yi et al. | 2025 | `papers/2025_ShorterBetter_Guiding_Reasoning...` | Finding optimal reasoning length. |
| Are Reasoning LLMs Robust... | von Recum et al. | 2026 | `papers/2026_Are_Reasoning_LLMs_Robust...` | Robustness to CoT interventions. |
| Elastic Reasoning | Xu et al. | 2025 | `papers/2025_Scalable_Chain_of_Thoughts...` | Separating thinking and solution phases. |
| DRPO | Li et al. | 2025 | `papers/2025_DRPO_Efficient_Reasoning...` | Decoupled reward for efficiency. |
| Compositionality Gap | Press et al. | 2022 | `papers/2022_Measuring_and_Narrowing...` | CoT and self-ask benefits. |

## Datasets
Total datasets sampled: 3

| Name | Source | Task | Location | Notes |
|------|--------|------|----------|-------|
| GSM8K | `openai/gsm8k` | Math reasoning | `datasets/gsm8k_samples.json` | Baseline reasoning benchmark. |
| SVAMP | `ChilleD/SVAMP` | Arithmetic robustness | `datasets/svamp_samples.json` | Tests robustness to variations. |
| StrategyQA | `tasksource/strategy-qa` | Multi-hop logic | `datasets/strategyqa_samples.json` | Multi-step reasoning. |

## Code Repositories
Total repositories cloned: 4

| Name | URL | Purpose | Location |
|------|-----|---------|----------|
| ShorterBetter | `github.com/JingyangYi/ShorterBetter` | Optimal length RL | `code/ShorterBetter/` |
| DRPO | `github.com/Optimization-AI/DRPO` | Efficient reasoning policy | `code/DRPO/` |
| Elastic-Reasoning | `github.com/SalesforceAIResearch/Elastic-Reasoning` | Adaptive scaling | `code/Elastic-Reasoning/` |
| RLLM-CoT-Robustness | `github.com/ExplainableML/RLLM-CoT-Robustness` | Robustness testing | `code/RLLM-CoT-Robustness/` |

## Recommendations for Experiment Design
1.  **Primary Dataset**: Use GSM8K for in-distribution performance and SVAMP/GSM-Plus for out-of-distribution robustness testing.
2.  **Baselines**: Compare "Standard CoT" (unconstrained) against "Shortest Correct CoT" (using SOL from ShorterBetter) and "Long CoT" (scaling token budget as in "Beyond What Seems Necessary").
3.  **Metrics**: Measure accuracy, token length, and "Robustness to Intervention" (perturbing steps mid-generation).
4.  **Key Mechanism to Test**: Verify if increasing the reasoning token budget improves OOD accuracy even when ID accuracy is already at 100%.
