import arxiv
import os
import requests

papers = [
    "Beyond What Seems Necessary: Hidden Gains from Scaling Training-Time Reasoning Length under Outcome Supervision",
    "ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning",
    "Are Reasoning LLMs Robust to Interventions on Their Chain-of-Thought?",
    "Scalable Chain of Thoughts via Elastic Reasoning",
    "DRPO: Efficient Reasoning via Decoupled Reward Policy Optimization",
    "Measuring and Narrowing the Compositionality Gap in Language Models"
]

os.makedirs("papers", exist_ok=True)

client = arxiv.Client()

for title in papers:
    print(f"Searching for: {title}")
    search = arxiv.Search(
        query=f'ti:"{title}"',
        max_results=1
    )
    
    results = list(client.results(search))
    if results:
        paper = results[0]
        filename = f"{paper.published.year}_{paper.title.replace(' ', '_').replace(':', '')[:50]}.pdf"
        filepath = os.path.join("papers", filename)
        print(f"Found: {paper.title} ({paper.entry_id})")
        paper.download_pdf(dirpath="papers", filename=filename)
        print(f"Downloaded to {filepath}")
    else:
        # Try broader search without title constraint if first fails
        print(f"Direct title search failed for '{title}', trying broader search...")
        search = arxiv.Search(query=title, max_results=1)
        results = list(client.results(search))
        if results:
            paper = results[0]
            filename = f"{paper.published.year}_{paper.title.replace(' ', '_').replace(':', '')[:50]}.pdf"
            filepath = os.path.join("papers", filename)
            print(f"Found (broad): {paper.title} ({paper.entry_id})")
            paper.download_pdf(dirpath="papers", filename=filename)
            print(f"Downloaded to {filepath}")
        else:
            print(f"Could not find paper: {title}")
