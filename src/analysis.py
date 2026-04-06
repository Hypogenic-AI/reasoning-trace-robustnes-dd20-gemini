import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

def analyze_results(csv_path):
    df = pd.read_csv(csv_path)
    
    # Deduplicate
    initial_count = len(df)
    df = df.drop_duplicates(subset=['dataset', 'question', 'length_type'])
    print(f"Deduplicated from {initial_count} to {len(df)} rows.")
    
    # Save clean results
    df.to_csv("results/clean_results.csv", index=False)
    
    # Summary stats
    summary = df.groupby(['dataset', 'length_type']).agg({
        'correct': 'mean',
        'token_length': 'mean'
    }).reset_index()
    
    # Print summary
    print("\nCleaned Summary Statistics:")
    pivot_acc = summary.pivot(index='dataset', columns='length_type', values='correct')
    pivot_tokens = summary.pivot(index='dataset', columns='length_type', values='token_length')
    
    print("\nAccuracy (Success Rate):")
    print(pivot_acc)
    print("\nAverage Reasoning Length (Tokens):")
    print(pivot_tokens)
    
    # Visualization: Accuracy across length types
    plt.figure(figsize=(10, 6))
    sns.barplot(data=df, x='dataset', y='correct', hue='length_type', ci=95)
    plt.title("Reasoning Accuracy by Trace Length across Datasets")
    plt.ylabel("Accuracy")
    plt.xlabel("Dataset")
    plt.ylim(0, 1.1)
    plt.legend(title="Trace Length")
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.savefig("figures/accuracy_comparison.png")
    
    # Visualization: Token Length vs. Accuracy (per dataset)
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=summary, x='token_length', y='correct', hue='dataset', style='length_type', s=100)
    plt.title("Accuracy vs. Reasoning Length")
    plt.xlabel("Average Completion Tokens")
    plt.ylabel("Accuracy")
    plt.grid(True)
    plt.savefig("figures/acc_vs_length.png")
    
    # Visualization: OOD Robustness Gap (GSM8K vs SVAMP)
    # SVAMP is OOD arithmetic variation of GSM8K
    gsm8k_acc = pivot_acc.loc['gsm8k']
    svamp_acc = pivot_acc.loc['svamp']
    gap = gsm8k_acc - svamp_acc
    print("\nOOD Robustness Gap (GSM8K - SVAMP):")
    print(gap)

    return summary

if __name__ == "__main__":
    if os.path.exists("results/final_results.csv"):
        analyze_results("results/final_results.csv")
    else:
        print("Final results CSV not found.")
