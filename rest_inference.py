import os
import requests
# Get Gemini API key
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing!")
# Gemini REST API endpoint
url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"
# Request headers
headers = {
    "Content-Type": "application/json",
    "x-goog-api-key": api_key
}
# Request data
data = {"contents": [{"parts": [{"text": "Explain Artificial Intelligence in simple English."}]}]}
# Send HTTP POST request
response = requests.post(
    url,
    headers=headers,
    json=data
)
# Display response
print("HTTP Status Code:", response.status_code)
if response.status_code == 200:
    result = response.json()
    answer = result["candidates"][0]["content"]["parts"][0]["text"]
    print("\nAI Response:")
    print(answer)
else:
    print("\nAPI Error:")
    print(response.text)
