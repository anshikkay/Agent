from dotenv import load_dotenv
import os
from composio import Composio

load_dotenv()
composio = Composio(
    api_key=os.getenv("COMPOSIO_API_KEY"),
    toolkit_versions={"composio_search": "20260618_00"}
)

fetch_response = composio.tools.execute(
    user_id="default",
    slug="COMPOSIO_SEARCH_FETCH_URL_CONTENT",
    arguments={"urls": ["https://docs.stripe.com/api/authentication"]}
)
print("--- Fetch response ---")
print(fetch_response)