from fastapi import FastAPI  # type: ignore[reportMissingImports]
from pydantic import BaseModel  # type: ignore[reportMissingImports]

app = FastAPI(title="Text Analyzer API")

class TextInput(BaseModel):
    text: str

@app.post("/analyze")
def analyze_text(data: TextInput):
    words = data.text.split()
    word_count = len(words)
    char_count = len(data.text)
    reading_time_sec = round((word_count / 200) * 60, 2)  

    return {
        "word_count": word_count,
        "character_count": char_count,
        "estimated_reading_time_seconds": reading_time_sec
    }