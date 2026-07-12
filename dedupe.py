import json

with open("data_pass1.json", "r", encoding="utf-8") as f:
    results = json.load(f)

print(f"Before dedupe: {len(results)} entries")

best_by_app = {}
for r in results:
    app = r["app"]
    if app not in best_by_app:
        best_by_app[app] = r
    else:
        # keep whichever entry has higher confidence
        if r.get("confidence", 0) > best_by_app[app].get("confidence", 0):
            best_by_app[app] = r

cleaned = list(best_by_app.values())
print(f"After dedupe: {len(cleaned)} entries")

with open("data_pass1.json", "w", encoding="utf-8") as f:
    json.dump(cleaned, f, indent=2)

print("Saved cleaned data_pass1.json")