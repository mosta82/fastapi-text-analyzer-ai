import os
import re
from pathlib import Path

try:
    load_dotenv = __import__("dotenv").load_dotenv
except ModuleNotFoundError:
    def load_dotenv():
        env_file = Path(".env")
        if env_file.exists():
            for line in env_file.read_text().splitlines():
                key, separator, value = line.partition("=")
                if separator and key.strip() and not key.strip().startswith("#"):
                    os.environ.setdefault(key.strip(), value.strip().strip("\"'"))

from fastapi import FastAPI, Header, HTTPException
from google import genai
from pydantic import BaseModel

# Load environment variables from .env file
load_dotenv()

app = FastAPI(title="Text Analyzer API")

VALID_API_KEY = os.getenv("API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Initialize Gemini client when API key is available
gemini_client = genai.Client(api_key=GEMINI_API_KEY) if GEMINI_API_KEY else None

class TextInput(BaseModel):
    text: str

@app.post("/analyze")
def analyze_text(data: TextInput, x_api_key: str | None = Header(default=None)):
    # Validate API key from request header
    if not VALID_API_KEY or x_api_key != VALID_API_KEY:
        raise HTTPException(status_code=401, detail="Invalid or missing API Key")

    words = data.text.split()
    word_count = len(words)
    char_count = len(data.text)
    # Count sentences split by terminal punctuation marks
    sentences = [s.strip() for s in re.split(r"[.!?]+", data.text) if s.strip()]
    sentence_count = len(sentences)
    # Estimate reading time assuming 200 words per minute
    reading_time_sec = round((word_count / 200) * 60, 2)

    return {
        "word_count": word_count,
        "character_count": char_count,
        "sentence_count": sentence_count,
        "estimated_reading_time_seconds": reading_time_sec
    }

@app.post("/summarize")
def summarize_text(data: TextInput, x_api_key: str | None = Header(default=None)):
    # Validate API key from request header
    if not VALID_API_KEY or x_api_key != VALID_API_KEY:
        raise HTTPException(status_code=401, detail="Invalid or missing API Key")

    if not gemini_client:
        raise HTTPException(status_code=500, detail="GEMINI_API_KEY is not configured")

    # Generate concise summary using Gemini Flash-Lite model
    response = gemini_client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"Summarize the following text concisely:\n\n{data.text}",
    )

    return {"summary": response.text}

@app.post("/sentiment")
def analyze_sentiment(data: TextInput, x_api_key: str | None = Header(default=None)):
    # Validate API key from request header
    if not VALID_API_KEY or x_api_key != VALID_API_KEY:
        raise HTTPException(status_code=401, detail="Invalid or missing API Key")

    if not gemini_client:
        raise HTTPException(status_code=500, detail="GEMINI_API_KEY is not configured")

    # Classify text sentiment and provide a brief reason
    response = gemini_client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=(
            "Classify the sentiment of the following text as Positive, Negative, "
            "or Neutral, followed by a concise one-sentence reason:\n\n"
            f"{data.text}"
        ),
    )

    return {"sentiment": response.text}