import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
print(f"API Key loaded: {api_key[:10]}...")  # Show first 10 chars for verification

client = genai.Client(api_key=api_key)

try:
    response = client.models.generate_content(
        model="gemini-2.0-flash-001", 
        contents="Hello, test message"
    )
    print("SUCCESS! API is working.")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"ERROR: {e}")
