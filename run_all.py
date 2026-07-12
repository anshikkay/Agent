import json
import time
import os
from apps_list import APPS
from research import research_app

OUTPUT_FILE = "data_pass1.json"
DELAY_SECONDS = 6  # be polite to free-tier rate limits

def load_existing():
    if os.path.exists(OUTPUT_FILE):
        with open(OUTPUT_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_results(results):
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

def main():
    results = load_existing()

    # Only count an app as "done" if it succeeded — retry anything that failed or is low-confidence
    done_apps = {
        r["app"] for r in results
        if r.get("confidence", 0) >= 3 and r.get("buildability_verdict") != "blocked"
    }

    for i, entry in enumerate(APPS, start=1):
        if entry["app"] in done_apps:
            print(f"[{i}/100] SKIP (already done): {entry['app']}")
            continue

        print(f"[{i}/100] Researching: {entry['app']} ...", end=" ")
        try:
            result = research_app(entry["app"], entry["category"], entry["hint"])
            results.append(result)
            save_results(results)
            print(f"done (confidence={result.get('confidence')})")
        except Exception as e:
            print(f"FAILED: {e}")
            results.append({
                "app": entry["app"],
                "category": entry["category"],
                "one_liner": "unclear",
                "auth_methods": [],
                "self_serve": "unclear",
                "api_surface": "unclear",
                "api_breadth": "unclear",
                "mcp_exists": False,
                "mcp_link": None,
                "buildability_verdict": "blocked",
                "main_blocker": f"Pipeline crash: {str(e)[:200]}",
                "evidence_url": "none",
                "confidence": 1,
                "notes": "Agent crashed on this app"
            })
            save_results(results)

        time.sleep(DELAY_SECONDS)

    print(f"\nDone. {len(results)}/100 apps processed. Saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()