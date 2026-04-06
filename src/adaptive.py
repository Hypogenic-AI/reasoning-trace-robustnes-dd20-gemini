import os
import json
import pandas as pd
from tqdm import tqdm
from models import OpenRouterModel
from prompts import PROMPT_TEMPLATES, get_user_prompt
from evaluate import extract_answer, is_correct

def run_adaptive_experiment(dataset_path, dataset_type, n_samples=30):
    model = OpenRouterModel(model_name="openai/gpt-4o")
    
    with open(dataset_path, 'r') as f:
        data = json.load(f)
    if len(data) > n_samples:
        import random
        random.seed(42)
        data = random.sample(data, n_samples)
    
    results = []
    
    for item in tqdm(data):
        question = item['question'] if 'question' in item else item['question_concat']
        target = item['answer'] if 'answer' in item else item['Answer']
        
        # 1. Get Concise Answer + Confidence
        system_concise = PROMPT_TEMPLATES['concise']['system']
        user_prompt = get_user_prompt(question, dataset_type)
        user_prompt_conf = user_prompt + "\n\nAlso, state your confidence in this answer as a score between 0 and 100. Format: 'Confidence: <score>'"
        
        try:
            resp_c, usage_c = model.generate(user_prompt_conf, system_prompt=system_concise, temperature=0.0)
            
            # Extract answer and confidence
            pred_c = extract_answer(resp_c, dataset_type)
            import re
            conf_match = re.search(r"Confidence:\s*(\d+)", resp_c)
            confidence = int(conf_match.group(1)) if conf_match else 100
            
            tokens_used = usage_c.get('completion_tokens', 0)
            
            final_pred = pred_c
            strategy = "concise_only"
            
            # 2. Adaptive Step: If confidence < 90, run Verbose
            if confidence < 90:
                strategy = "adaptive_verbose"
                system_verbose = PROMPT_TEMPLATES['verbose']['system']
                resp_v, usage_v = model.generate(user_prompt, system_prompt=system_verbose, temperature=0.0)
                pred_v = extract_answer(resp_v, dataset_type)
                final_pred = pred_v
                tokens_used += usage_v.get('completion_tokens', 0)
            
            results.append({
                "dataset": dataset_type,
                "question": question,
                "ground_truth": target,
                "confidence_score": confidence,
                "strategy_used": strategy,
                "final_predicted": final_pred,
                "correct": is_correct(final_pred, target, dataset_type),
                "total_tokens": tokens_used
            })
            
        except Exception as e:
            print(f"Error: {e}")
            continue
            
    return pd.DataFrame(results)

if __name__ == "__main__":
    # Test on StrategyQA where gap was largest
    df_adaptive = run_adaptive_experiment("datasets/strategyqa_samples.json", "strategyqa", n_samples=20)
    df_adaptive.to_csv("results/adaptive_results.csv", index=False)
    print("\nAdaptive Strategy Results:")
    print(df_adaptive.groupby("strategy_used").agg({"correct": "mean", "total_tokens": "mean", "question": "count"}))
    print(f"\nOverall Adaptive Accuracy: {df_adaptive['correct'].mean():.4f}")
    print(f"Overall Average Tokens: {df_adaptive['total_tokens'].mean():.2f}")
