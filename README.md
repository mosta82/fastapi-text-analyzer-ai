# FastAPI Text Analyzer AI

A FastAPI-based text analysis and AI processing backend protected by header API key authentication (`X-API-Key`) and powered by Google Gemini (`gemini-3.5-flash-lite`).

## Features & Endpoints

- `POST /analyze`: Returns text metrics including `word_count`, `character_count`, `sentence_count`, and `estimated_reading_time_seconds`.
- `POST /summarize`: Generates a concise summary of the input text using Gemini.
- `POST /sentiment`: Classifies text sentiment (`Positive`, `Negative`, or `Neutral`) with a brief explanation.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Create a `.env` file in the project root:
   ```env
   API_KEY=your-api-key
   GEMINI_API_KEY=your-gemini-api-key
   ```

## Run the Server

```bash
uvicorn main:app --reload
```

Interactive API docs are available at `http://127.0.0.1:8000/docs`.