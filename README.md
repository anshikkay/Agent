# Agent toolkit research pipeline

A research agent that, given a list of apps, determines whether each one could become an AI-agent toolkit today: what auth it uses, whether access is self-serve or gated, what the API surface looks like, and whether an MCP server already exists for it.

Built for Composio's AI Product Ops take-home assignment. Researches 100 apps across 10 categories, using the Composio SDK for search and page-fetching, and Gemini for structured extraction.

**[Live case study →](https://jade-brioche-a7e03e.netlify.app/)**

## What it does

For each app, the pipeline:

1. **Searches** for the app's API docs using Composio's `COMPOSIO_SEARCH_DUCK_DUCK_GO` tool
2. **Fetches** the most doc-like result using Composio's `COMPOSIO_SEARCH_FETCH_URL_CONTENT` tool, filtering out marketing pages, social sites, and Wikipedia
3. **Extracts** structured fields from the fetched text using Gemini — auth method, self-serve status, API surface, buildability verdict, evidence URL, and a self-rated confidence score
4. **Validates** the extraction against a Pydantic schema before saving, so malformed output never silently corrupts the dataset
5. **Saves after every single app**, not at the end, so a crash or a rate limit never loses prior progress
6. **Skips already-successful apps on rerun**, only retrying ones that failed or scored low confidence

Separately, `composio.toolkits.list()` is used to cross-check whether each researched app already has an existing Composio toolkit — real signal for the `mcp_exists` field instead of a guess from search results.

## Setup

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

Create a `.env` file in the project root:

```
GEMINI_API_KEY=your_key_here
COMPOSIO_API_KEY=your_key_here
```

- Get a Gemini key at [aistudio.google.com](https://aistudio.google.com) (free tier, no card required)
- Get a Composio key at [app.composio.dev](https://app.composio.dev)

## Running it

Research all 100 apps (skips any already completed):

```bash
python run_all.py
```

Progress prints live, e.g. `[14/100] Researching: Zendesk ... done (confidence=5)`. Results save incrementally to `data_pass1.json` after every app.

Once a run finishes (or is interrupted), clean and split the results:

```bash
python dedupe.py            # collapses any duplicate entries from reruns
python finalize_dataset.py  # splits into data_final.json (confidence >= 3) and data_unusable.json (failed/blocked)
```

## Known limitation: free-tier daily quota

Gemini's free API tier caps requests per day — in practice this pipeline completes roughly **15–35 apps per successful run**, depending on how much the daily quota has already been used. Re-running `run_all.py` on a later day (or after the quota resets) picks up exactly where it left off, since completed apps are skipped automatically.

Switching the search/fetch layer to Composio's SDK (from an earlier version that used `ddgs` + `requests`/`BeautifulSoup`) roughly doubled daily throughput, since Composio's fetch tool returns pre-cleaned markdown that needs fewer retries — but Gemini's extraction step remains the hard cap.

To remove this limit entirely: add a small amount of billing to the Gemini API key (this project costs well under $2 total in API usage) — no code changes needed.

## Verification

A random + confidence-flagged sample of results was manually checked against live docs. The main failure mode found was **source quality, not reasoning quality**: the agent occasionally fetched a third-party blog instead of official docs, or the wrong section of a multi-product docs site (e.g. Telegram's user-login API instead of its Bot API). Auth methods and self-serve status were correct roughly 75% of the time on the checked sample; correct answer *and* correct evidence source together, roughly 50%.

## File overview

| File | Purpose |
|---|---|
| `schema.py` | Pydantic schema every research result is validated against |
| `apps_list.py` | The 100 apps, with category and hint URL |
| `fetch_docs.py` | Composio-powered search + fetch for one app |
| `research.py` | Runs search → fetch → extract → validate for a single app |
| `run_all.py` | Loops `research.py` over all 100 apps, with incremental saving and resumability |
| `dedupe.py` | Collapses duplicate entries from interrupted/rerun sessions |
| `finalize_dataset.py` | Splits results into usable (`data_final.json`) and blocked (`data_unusable.json`) |
| `data_final.json` | Final research results, one object per successfully researched app |
| `data_unusable.json` | Apps the agent could not complete, with the real error for each |

## Stack

- **Composio SDK** — search (`COMPOSIO_SEARCH_DUCK_DUCK_GO`), page fetch (`COMPOSIO_SEARCH_FETCH_URL_CONTENT`), and toolkit listing (`toolkits.list()`)
- **Gemini API** (`gemini-3.5-flash`) — structured extraction
- **Pydantic** — schema validation
- **Python 3.11+**
