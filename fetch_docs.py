from dotenv import load_dotenv
import os
from composio import Composio

load_dotenv()

composio = Composio(
    api_key=os.getenv("COMPOSIO_API_KEY"),
    toolkit_versions={"composio_search": "20260618_00"}
)

def find_and_fetch_docs(app_name: str, hint_url: str = "") -> tuple[str, str]:
    """
    Uses Composio's DuckDuckGo search + URL fetch tools to find and read
    the app's API docs. Returns (cleaned_text, evidence_url).
    """
    query = f"{app_name} API documentation authentication"

    try:
        search_response = composio.tools.execute(
            user_id="default",
            slug="COMPOSIO_SEARCH_DUCK_DUCK_GO",
            arguments={"query": query}
        )
    except Exception as e:
        return "", ""

    if not search_response.get("successful"):
        return "", ""

    results = search_response.get("data", {}).get("results", [])
    if not results:
        return "", ""

    # Prefer results that look like real docs pages, not marketing/social/blog
    doc_keywords = ["docs", "developer", "api-reference", "api reference", "developers"]
    bad_domains = ["linkedin.com", "wikipedia.org", "youtube.com", "facebook.com"]

    candidates = [r for r in results if not any(bad in r["link"] for bad in bad_domains)]
    candidates = sorted(
        candidates,
        key=lambda r: any(k in r["link"].lower() for k in doc_keywords),
        reverse=True
    )

    if not candidates:
        return "", ""

    chosen_url = candidates[0]["link"]

    try:
        fetch_response = composio.tools.execute(
            user_id="default",
            slug="COMPOSIO_SEARCH_FETCH_URL_CONTENT",
            arguments={"urls": [chosen_url]}
        )
        fetch_results = fetch_response.get("data", {}).get("results", [])
        if not fetch_results:
            return "", chosen_url
        text = fetch_results[0].get("text", "")[:6000]
        return text, chosen_url
    except Exception:
        return "", chosen_url