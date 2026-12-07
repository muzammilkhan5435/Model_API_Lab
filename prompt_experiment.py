
import os
from google import genai

# Get Gemini API key
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing!")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Select AI model
MODEL = "gemini-3.5-flash-lite"

# Prompt A - Vague
# prompt = "Explain AI."
prompt = "You are an AI instructor. Explain Artificial Intelligence to a beginner in 5 bullet points. Use simple English and provide one real-world example."

# print("Prompt A:", prompt)
print("Prompt B:", prompt)
print("\nSending request to Gemini...")

response = client.models.generate_content(
    model=MODEL,
    contents=prompt
)

print("\nAI Response:")
print(response.text)
