from dotenv import load_dotenv
import os
from composio import Composio

load_dotenv()
composio = Composio(api_key=os.getenv("COMPOSIO_API_KEY"))

# List available toolkits/apps Composio already supports
toolkits = composio.toolkits.list()  # method name may differ — see note below
print(toolkits)