from dotenv import load_dotenv
import time
import os
import json
from google import genai
from schema import AppResearch
from fetch_docs import find_and_fetch_docs

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

SCHEMA_INSTRUCTIONS = """
Respond ONLY with a single JSON object, no markdown, no backticks, no preamble.
It must match exactly this structure:
{
  "app": string,
  "category": string,
  "one_liner": string,
  "auth_methods": [string],
  "self_serve": "free" | "trial" | "paid_plan" | "partner_gated" | "unclear",
  "api_surface": "REST" | "GraphQL" | "REST+GraphQL" | "none" | "unclear",
  "api_breadth": string,
  "mcp_exists": boolean,
  "mcp_link": string or null,
  "buildability_verdict": "ready" | "blocked_partial" | "blocked",
  "main_blocker": string or null,
  "evidence_url": string,
  "confidence": integer 1-5,
  "notes": string
}
If the provided text doesn't answer something, say "unclear" or null rather than guessing.
"""

def research_app(app_name: str, category: str, hint_url: str = "") -> dict:
    text, evidence_url = find_and_fetch_docs(app_name, hint_url)

    if not text:
        return {
            "app": app_name,
            "category": category,
            "one_liner": "unclear",
            "auth_methods": [],
            "self_serve": "unclear",
            "api_surface": "unclear",
            "api_breadth": "unclear",
            "mcp_exists": False,
            "mcp_link": None,
            "buildability_verdict": "blocked",
            "main_blocker": "Could not fetch any docs page",
            "evidence_url": evidence_url or "none found",
            "confidence": 1,
            "notes": "Search/fetch failed"
        }

    prompt = f"""
    You are researching {app_name} (category: {category}) to assess if it can
    become an AI-agent toolkit.

    {SCHEMA_INSTRUCTIONS}

    Here is text fetched from their docs page ({evidence_url}):
    {text}
    """

    response = None
    last_error = None
    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash",
                contents=prompt
            )
            break  # success, stop retrying
        except Exception as e:
            last_error = e
            wait = 5 * (attempt + 1)  # 5s, 10s, 15s
            print(f"    (retry {attempt+1}/3 after error: {str(e)[:80]}... waiting {wait}s)")
            time.sleep(wait)

    if response is None:
        raise last_error

    raw = response.text.strip()
    # strip accidental markdown fences if the model adds them anyway
    if raw.startswith("```"):
        raw = raw.strip("`")
        raw = raw.replace("json", "", 1).strip()

    try:
        data = json.loads(raw)
        validated = AppResearch(**data)
        return validated.model_dump()
    except Exception as e:
        return {
            "app": app_name,
            "category": category,
            "one_liner": "unclear",
            "auth_methods": [],
            "self_serve": "unclear",
            "api_surface": "unclear",
            "api_breadth": "unclear",
            "mcp_exists": False,
            "mcp_link": None,
            "buildability_verdict": "blocked",
            "main_blocker": f"Parse error: {str(e)[:200]}",
            "evidence_url": evidence_url,
            "confidence": 1,
            "notes": raw[:300]
        }


if __name__ == "__main__":
    result = research_app("Stripe", "Finance and Fintech", "stripe.com")
    print(json.dumps(result, indent=2))