from dotenv import load_dotenv
import os
from composio import Composio

load_dotenv()
composio = Composio(api_key=os.getenv("COMPOSIO_API_KEY"))

tools = composio.tools.get(user_id="default", toolkits=["composio_search"])

for t in tools:
    print(t.slug if hasattr(t, "slug") else t)