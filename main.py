
import os
import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

# Create FastAPI application
app = FastAPI(
    title="AI Model API",
    description="API for AI Model Integration Lab",
    version="1.0"
)

# Gemini API configuration
MODEL_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"


# Request data validation
class PromptRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=4000)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "AI Model API is running successfully!"
    }


# Generate endpoint
@app.post("/generate")
def generate(request: PromptRequest):

    # Get API key
    api_key = os.environ.get("GEMINI_API_KEY")

    if not api_key:
        raise HTTPException(
            status_code=500,
            detail="Gemini API key is missing!"
        )

    # Prepare request headers
    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": api_key
    }

    # Prepare prompt data
    data = {
        "contents": [
            {
                "parts": [
                    {
                        "text": request.prompt
                    }
                ]
            }
        ]
    }

    try:
        # Send request to Gemini
        response = requests.post(
            MODEL_URL,
            headers=headers,
            json=data,
            timeout=30
        )

        # Display actual provider error in deployment logs
        if response.status_code != 200:
            print("Gemini Error Status:", response.status_code)
            print("Gemini Error Details:", response.text[:1000])

            raise HTTPException(
                status_code=502,
                detail=f"AI provider failed with status {response.status_code}"
            )

        # Process successful response
        result = response.json()

        answer = result["candidates"][0]["content"]["parts"][0]["text"]

        return {
            "prompt": request.prompt,
            "ai_response": answer
        }

    except HTTPException:
        raise

    except requests.RequestException as e:
        print("Connection Error:", str(e))
        raise HTTPException(
            status_code=502,
            detail="Unable to connect to AI provider."
        )

    except (KeyError, IndexError, TypeError) as e:
        print("Invalid Provider Response:", str(e))
        raise HTTPException(
            status_code=502,
            detail="Invalid response received from AI provider."
        )
