import arxiv
import os
import time

papers = [
    "Scalable Chain of Thoughts via Elastic Reasoning",
    "DRPO: Efficient Reasoning via Decoupled Reward Policy Optimization",
    "Measuring and Narrowing the Compositionality Gap in Language Models"
]

os.makedirs("papers", exist_ok=True)
client = arxiv.Client()

for title in papers:
    print(f"Searching for: {title}")
    search = arxiv.Search(query=f'ti:"{title}"', max_results=1)
    results = list(client.results(search))
    if results:
        paper = results[0]
        filename = f"{paper.published.year}_{paper.title.replace(' ', '_').replace(':', '')[:50]}.pdf"
        print(f"Found: {paper.title} ({paper.entry_id})")
        paper.download_pdf(dirpath="papers", filename=filename)
        print(f"Downloaded to papers/{filename}")
        time.sleep(10) # 10 second delay
    else:
        print(f"Could not find: {title}")
