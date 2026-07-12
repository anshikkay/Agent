from dotenv import load_dotenv
import os
from composio import Composio

load_dotenv()
composio = Composio(
    api_key=os.getenv("COMPOSIO_API_KEY"),
    toolkit_versions={"composio_search": "20260618_00"}
)

search_response = composio.tools.execute(
    user_id="default",
    slug="COMPOSIO_SEARCH_DUCK_DUCK_GO",
    arguments={"query": "Stripe API authentication documentation"}
)
print("--- Search response ---")
print(search_response)