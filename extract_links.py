import re
from pypdf import PdfReader
import os

def extract_links(pdf_path):
    links = []
    try:
        reader = PdfReader(pdf_path)
        for page in reader.pages:
            text = page.extract_text()
            urls = re.findall(r'https?://github\.com/[a-zA-Z0-9._/-]+', text)
            links.extend(urls)
    except Exception as e:
        print(f"Error reading {pdf_path}: {e}")
    return list(set(links))

os.makedirs("code", exist_ok=True)
for file in os.listdir("papers"):
    if file.endswith(".pdf"):
        print(f"Links in {file}:")
        links = extract_links(os.path.join("papers", file))
        for link in links:
            print(f"  - {link}")
