from ddgs import DDGS

results = DDGS().text("Stripe API authentication documentation", max_results=5)

for r in results:
    print(r["title"])
    print(r["href"])
    print(r["body"])
    print("---")