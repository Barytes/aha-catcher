# Aha! Catcher

A web-based MVP for capturing fleeting ideas with zero friction.

## What it does

Aha! Catcher continuously records audio from your microphone (keeping the last 30 seconds). When you have an idea, simply click the "Capture Aha!" button to:

1. Transcribe the audio using AI
2. Automatically search for related research
3. Display both results for later review

## Quick Start

### Prerequisites

- Python 3.11+
- A microphone

### Setup

1. Clone the repository
2. Create a `.env` file with your API token:
   ```bash
   cp .env.example .env
   # Edit .env and add your AI_BUILDER_TOKEN
   ```
3. Create virtual environment and install dependencies:
   ```bash
   uv venv
   uv pip install fastapi uvicorn httpx python-multipart
   ```

### Run

```bash
source .venv/bin/activate
python -m uvicorn server:app --host 0.0.0.0 --port 8000
```

Open http://localhost:8000 in your browser, allow microphone access, and click "Capture Aha!" to test.

## Project Structure

- `index.html` - Frontend with audio recording and results display
- `server.py` - FastAPI proxy server (handles CORS and API requests)
- `.env` - API credentials (not committed to Git)

## License

MIT