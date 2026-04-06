import os
import json
import random
import pandas as pd
from tqdm import tqdm
from models import OpenRouterModel
from prompts import PROMPT_TEMPLATES, get_user_prompt
from evaluate import extract_answer, is_correct

def set_seed(seed=42):
    random.seed(seed)

def load_data(dataset_path, dataset_type, n_samples=100):
    with open(dataset_path, 'r') as f:
        data = json.load(f)
    
    if len(data) > n_samples:
        data = random.sample(data, n_samples)
    
    processed = []
    for item in data:
        if dataset_type == "gsm8k":
            # Extract final number from answer
            ans_str = item['answer'].split('####')[-1].strip().replace(',', '')
            processed.append({
                "question": item['question'],
                "answer": float(ans_str)
            })
        elif dataset_type == "svamp":
            processed.append({
                "question": item['question_concat'],
                "answer": float(item['Answer'])
            })
        elif dataset_type == "strategyqa":
            processed.append({
                "question": item['question'],
                "answer": item['answer']
            })
    return processed

def run_experiment(datasets, model_name="openai/gpt-4o", n_samples=50):
    model = OpenRouterModel(model_name=model_name)
    all_results = []

    for ds_name, ds_path, ds_type in datasets:
        print(f"--- Starting dataset: {ds_name} ---")
        
        # Check if intermediate results exist
        intermediate_path = f"results/intermediate_{ds_name}.json"
        if os.path.exists(intermediate_path):
            print(f"Loading existing results for {ds_name}")
            with open(intermediate_path, "r") as f:
                ds_results = json.load(f)
            all_results.extend(ds_results)
            continue

        data = load_data(ds_path, ds_type, n_samples=n_samples)
        ds_results = []
        
        for i, item in enumerate(data):
            print(f"Processing sample {i+1}/{n_samples} for {ds_name}...")
            for length_type in ["concise", "standard", "verbose"]:
                system_prompt = PROMPT_TEMPLATES[length_type]['system']
                user_prompt = get_user_prompt(item['question'], ds_type)
                
                try:
                    response, usage = model.generate(
                        user_prompt, 
                        system_prompt=system_prompt,
                        temperature=0.0 # Use greedy for consistency
                    )
                    
                    predicted = extract_answer(response, ds_type)
                    correct = is_correct(predicted, item['answer'], ds_type)
                    
                    res_item = {
                        "dataset": ds_name,
                        "type": ds_type,
                        "length_type": length_type,
                        "question": item['question'],
                        "ground_truth": item['answer'],
                        "response": response,
                        "predicted": predicted,
                        "correct": correct,
                        "usage": usage,
                        "token_length": usage.get('completion_tokens', 0)
                    }
                    ds_results.append(res_item)
                    all_results.append(res_item)
                except Exception as e:
                    print(f"Error processing {ds_name} / {length_type}: {e}")
                    continue
            
            # Save intermediate results every sample to avoid loss
            with open(intermediate_path, "w") as f:
                json.dump(ds_results, f, indent=2)
            
    return pd.DataFrame(all_results)

if __name__ == "__main__":
    set_seed(42)
    
    datasets_to_run = [
        ("gsm8k", "datasets/gsm8k_samples.json", "gsm8k"),
        ("svamp", "datasets/svamp_samples.json", "svamp"),
        ("strategyqa", "datasets/strategyqa_samples.json", "strategyqa")
    ]
    
    df_results = run_experiment(datasets_to_run, n_samples=30)
    
    df_results.to_csv("results/final_results.csv", index=False)
    
    # Compute and print summary statistics
    summary = df_results.groupby(['dataset', 'length_type']).agg({
        'correct': 'mean',
        'token_length': 'mean'
    }).reset_index()
    
    print("\nSummary Statistics:")
    print(summary)
    summary.to_csv("results/summary_statistics.csv", index=False)
