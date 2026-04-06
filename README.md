# Reasoning Trace Robustness Investigation

This project investigates the relationship between the length of reasoning traces (Chain-of-Thought) and the robustness of Large Language Models (LLMs) to distribution shifts.

## Key Findings
- **Task Complexity is King:** Complex logic (StrategyQA) benefits significantly from verbose reasoning (97% vs 83% accuracy), while simple math (GSM8K) performs best with concise traces.
- **Scaling for Robustness:** Verbose traces maintain better stability on OOD arithmetic (SVAMP) compared to concise traces.
- **Adaptive Control:** A confidence-based adaptive strategy can save over 60% of tokens by only "thinking harder" when the model's internal confidence is low.

## How to Reproduce

### 1. Environment Setup
```bash
uv venv
source .venv/bin/activate
uv pip install -r pyproject.toml # Or use the src/ requirements
```

### 2. Run Experiments
Set your `OPENROUTER_KEY` and run:
```bash
./.venv/bin/python3 src/experiment.py
./.venv/bin/python3 src/adaptive.py
```

### 3. Generate Analysis
```bash
./.venv/bin/python3 src/analysis.py
./.venv/bin/python3 src/final_plot.py
```

## File Structure
- `src/`: Core implementation (models, prompts, evaluation, adaptive logic).
- `datasets/`: Sampled datasets (GSM8K, SVAMP, StrategyQA).
- `results/`: CSV and JSON results from experiments.
- `figures/`: Visualizations of accuracy vs length Pareto frontiers.
- `REPORT.md`: Comprehensive research report.

## Full Report
See [REPORT.md](REPORT.md) for detailed analysis and findings.
