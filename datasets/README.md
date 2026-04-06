# Downloaded Datasets

This directory contains samples of datasets used for investigating reasoning trace length and robustness.

## Dataset 1: GSM8K (Grade School Math 8K)
- **Source**: `openai/gsm8k`
- **Samples**: 100 in `datasets/gsm8k_samples.json`
- **Task**: Multi-step mathematical reasoning.
- **Why relevant**: Standard benchmark for Chain-of-Thought reasoning.

## Dataset 2: SVAMP (Simple Variations on Arithmetic Math Problems)
- **Source**: `ChilleD/SVAMP`
- **Samples**: 100 in `datasets/svamp_samples.json`
- **Task**: Robustness of arithmetic reasoning to word problem variations.
- **Why relevant**: Tests robustness to phrasing and distracting information.

## Dataset 3: StrategyQA
- **Source**: `tasksource/strategy-qa`
- **Samples**: 100 in `datasets/strategyqa_samples.json`
- **Task**: Multi-hop commonsense reasoning.
- **Why relevant**: Requires the model to decompose questions into sub-problems.

## Missing/Note
- `MATH` and `GSM-Plus` were not directly accessible due to name changes or access restrictions on the Hub.
- These three datasets provide a good mix of math (GSM8K), robustness (SVAMP), and logic (StrategyQA).

## Download Instructions (Full Dataset)
To download the full datasets, use the following code:
```python
from datasets import load_dataset

# GSM8K
gsm8k = load_dataset("openai/gsm8k", "main", split="test")

# SVAMP
svamp = load_dataset("ChilleD/SVAMP", split="test")

# StrategyQA
strategyqa = load_dataset("tasksource/strategy-qa", split="train")
```
