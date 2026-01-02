import os
from dotenv import load_dotenv
from google import genai
load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")
# The client gets the API key from the environment variable `GEMINI_API_KEY`.
client = genai.Client(api_key=api_key)

try:
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents="Explain how a Zettelkasten computer game for kids could work in a few words"  # String works for simple prompts
    )
    print('Prompt tokens: ', response.usage_metadata.prompt_token_count)
    print('Response tokens: ', response.usage_metadata.candidates_token_count)
    print(response.text)
except Exception as e:
    print(f"API call failed: {e}")  # Catch quotas or others
