import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
import os
from google import genai

load_dotenv()

# Step 1: fetch the real docs page
url = "https://docs.stripe.com/api/authentication"
headers = {"User-Agent": "Mozilla/5.0 (research agent test)"}
page = requests.get(url, headers=headers, timeout=10)

# Step 2: strip HTML down to readable text
soup = BeautifulSoup(page.text, "html.parser")
for tag in soup(["script", "style", "nav", "footer"]):
    tag.decompose()
text = soup.get_text(separator=" ", strip=True)
text = text[:5000]  # keep it short for this test

print("--- Fetched text preview ---")
print(text[:500])
print("...\n")

# Step 3: feed it to Gemini and ask for structured extraction
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

prompt = f"""
Based ONLY on the text below from Stripe's docs page, answer:
1. What auth method does Stripe's API use?
2. Is it self-serve (can a developer get a key for free/trial) or gated?

Text:
{text}
"""

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents=prompt
)

print("--- Gemini's extracted answer ---")
print(response.text)