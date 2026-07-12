from dotenv import load_dotenv
import os
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

grounding_tool = types.Tool(
    google_search=types.GoogleSearch()
)

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="What authentication method does Stripe's API use? Search their docs.",
    config=types.GenerateContentConfig(
        tools=[grounding_tool]
    )
)

print(response.text)

# Show what it actually searched/found, so you can confirm it's real grounding
if response.candidates[0].grounding_metadata:
    print("\n--- Sources used ---")
    for chunk in response.candidates[0].grounding_metadata.grounding_chunks:
        print(chunk.web.uri)