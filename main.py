from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Text Analyzer API")

VALID_API_KEY = "my-secret-api-key-123"

class TextInput(BaseModel):
    text: str

@app.post("/analyze")
def analyze_text(data: TextInput, x_api_key: str | None = Header(default=None)):
    # Validate API key from request header
    if x_api_key != VALID_API_KEY:
        raise HTTPException(status_code=401, detail="Invalid or missing API Key")

    words = data.text.split()
    word_count = len(words)
    char_count = len(data.text)
    # Estimate reading time assuming 200 words per minute
    reading_time_sec = round((word_count / 200) * 60, 2)

    return {
        "word_count": word_count,
        "character_count": char_count,
        "estimated_reading_time_seconds": reading_time_sec
    }