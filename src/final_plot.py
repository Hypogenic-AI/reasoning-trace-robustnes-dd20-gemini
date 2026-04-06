import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def final_plot():
    df_clean = pd.read_csv("results/clean_results.csv")
    
    # Calculate summary per dataset and length_type
    summary = df_clean.groupby(['dataset', 'length_type']).agg({
        'correct': 'mean',
        'token_length': 'mean'
    }).reset_index()
    
    # Create the plot
    plt.figure(figsize=(12, 7))
    sns.lineplot(data=summary, x='token_length', y='correct', hue='dataset', marker='o', linewidth=2.5, markersize=10)
    
    # Annotate points with length_type
    for i in range(len(summary)):
        plt.text(summary.token_length[i]+5, summary.correct[i], summary.length_type[i], fontsize=9)

    plt.title("The Pareto Frontier of Reasoning: Accuracy vs. Trace Length", fontsize=14)
    plt.xlabel("Average Completion Tokens", fontsize=12)
    plt.ylabel("Accuracy", fontsize=12)
    plt.ylim(0.7, 1.05)
    plt.grid(True, which='both', linestyle='--', alpha=0.5)
    plt.legend(title="Dataset")
    
    plt.tight_layout()
    plt.savefig("figures/pareto_frontier.png")
    print("Final Pareto plot saved to figures/pareto_frontier.png")

if __name__ == "__main__":
    final_plot()
