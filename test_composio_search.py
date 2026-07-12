from dotenv import load_dotenv
import os
from composio import Composio

load_dotenv()
composio = Composio(api_key=os.getenv("COMPOSIO_API_KEY"))

response = composio.toolkits.list()

print("Total toolkits:", response.total_items)
print("Total pages:", response.total_pages)
print()

matches = []
for item in response.items:
    haystack = f"{item.name} {item.slug} {item.meta.description}".lower()
    if any(kw in haystack for kw in ["search", "duck", "scrape", "web"]):
        matches.append(item)

print(f"Found {len(matches)} matching toolkits on this page:\n")
for m in matches:
    print(f"name={m.name} | slug={m.slug} | auth={m.auth_schemes} | no_auth={m.no_auth}")