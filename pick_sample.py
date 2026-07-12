import json
import random

with open("data_final.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Flag anything with confidence exactly 3 (borderline) or self_serve = "unclear"
flagged = [r for r in data if r.get("confidence") == 3 or r.get("self_serve") == "unclear"]
clean = [r for r in data if r not in flagged]

random.seed(42)  # reproducible sample
sample_flagged = random.sample(flagged, min(5, len(flagged)))
sample_clean = random.sample(clean, min(5, len(clean)))

sample = sample_flagged + sample_clean

print(f"Sample size: {len(sample)}\n")
for r in sample:
    print(f"{r['app']} | auth={r['auth_methods']} | self_serve={r['self_serve']} | evidence={r['evidence_url']}")

with open("verification_sample.json", "w", encoding="utf-8") as f:
    json.dump(sample, f, indent=2)