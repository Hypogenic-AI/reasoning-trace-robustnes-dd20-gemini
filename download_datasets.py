import os
import json
from datasets import load_dataset

os.makedirs("datasets", exist_ok=True)

configs = [
    ("openai/gsm8k", "main", "test", "gsm8k"),
    ("lighteval/MATH", "all", "test", "math"),
    ("strategy_qa", None, "train", "strategyqa"),
    ("ChilleD/SVAMP", None, "test", "svamp")
]

for repo, config, split, name in configs:
    print(f"Loading {name}...")
    try:
        if config:
            ds = load_dataset(repo, config, split=split)
        else:
            ds = load_dataset(repo, split=split)
        
        # Save first 100 samples as a local reference
        samples = ds.select(range(min(100, len(ds))))
        output_path = f"datasets/{name}_samples.json"
        with open(output_path, "w") as f:
            json.dump(list(samples), f, indent=2)
        print(f"Saved 100 samples of {name} to {output_path}")
    except Exception as e:
        print(f"Failed to load {name}: {e}")

# Search for GSM-Plus
print("Searching for GSM-Plus...")
try:
    ds = load_dataset("qiaoyitang/gsmplus", split="test")
    samples = ds.select(range(min(100, len(ds))))
    output_path = "datasets/gsmplus_samples.json"
    with open(output_path, "w") as f:
        json.dump(list(samples), f, indent=2)
    print(f"Saved 100 samples of GSM-Plus to {output_path}")
except Exception as e:
    print(f"Failed to load GSM-Plus: {e}")
