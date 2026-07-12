from dotenv import load_dotenv
import os
from composio import Composio

load_dotenv()
composio = Composio(api_key=os.getenv("COMPOSIO_API_KEY"))

toolkit = composio.toolkits.get(slug="composio_search")
print(toolkit)