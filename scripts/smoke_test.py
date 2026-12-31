import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
assert os.environ.get("GEMINI_API_KEY"), "Set GEMINI_API_KEY in .env first"

client = genai.Client()
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Reply with OK and a 5-word runtime check.",
)
print(response.text)

