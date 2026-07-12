import json

with open("data_pass1.json", "r", encoding="utf-8") as f:
    data = json.load(f)

usable = [r for r in data if r.get("confidence", 0) >= 3]
unusable = [r for r in data if r.get("confidence", 0) < 3]

print(f"Usable (confidence >= 3): {len(usable)}")
print(f"Unusable / blocked: {len(unusable)}")

with open("data_final.json", "w", encoding="utf-8") as f:
    json.dump(usable, f, indent=2)

with open("data_unusable.json", "w", encoding="utf-8") as f:
    json.dump(unusable, f, indent=2)

print("\nSaved data_final.json (your working dataset)")
print("Saved data_unusable.json (apps that defeated the agent — for your honesty section)")