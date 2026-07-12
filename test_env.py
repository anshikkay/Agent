from dotenv import load_dotenv
import os

load_dotenv()
key = os.getenv("ANTHROPIC_API_KEY")
print("Key found:", key is not None)
print("Key starts with:", key[:15] if key else "N/A")
print("Key length:", len(key) if key else 0)