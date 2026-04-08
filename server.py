from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
import httpx
import os

import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

app = FastAPI()

# Enable CORS for local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

API_BASE_URL = 'https://space.ai-builders.com/backend'
API_KEY = os.getenv('AI_BUILDER_TOKEN')

if not API_KEY:
    raise RuntimeError("AI_BUILDER_TOKEN environment variable is not set. Please create a .env file.")

@app.post('/transcribe')
async def transcribe(audio_file: UploadFile = File(...)):
    try:
        logger.info(f"Received file: {audio_file.filename}, content_type: {audio_file.content_type}, size: {len(await audio_file.read())}")
        await audio_file.seek(0)  # Reset file pointer
        content = await audio_file.read()
        logger.info(f"File content size: {len(content)} bytes")

        # Forward to API
        async with httpx.AsyncClient(timeout=60.0) as client:
            logger.info(f"Sending request to {API_BASE_URL}/v1/audio/transcriptions")
            response = await client.post(
                f'{API_BASE_URL}/v1/audio/transcriptions',
                headers={'Authorization': f'Bearer {API_KEY}'},
                files={'audio_file': (audio_file.filename or 'recording.webm', content, audio_file.content_type or 'audio/webm')}
            )
            logger.info(f"API response status: {response.status_code}")
            logger.info(f"API response body: {response.text[:500] if response.text else 'empty'}")
            return JSONResponse(status_code=response.status_code, content=response.json())
    except Exception as e:
        logger.error(f"Transcription error: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))

@app.post('/search')
async def search(request_data: dict):
    try:
        logger.info(f"Search request: {request_data}")
        async with httpx.AsyncClient(timeout=120.0) as client:
            response = await client.post(
                f'{API_BASE_URL}/v1/search/',
                headers={'Authorization': f'Bearer {API_KEY}', 'Content-Type': 'application/json'},
                json=request_data
            )
            logger.info(f"Search API response status: {response.status_code}")
            logger.info(f"Search API response body: {response.text[:500] if response.text else 'empty'}")
            return JSONResponse(status_code=response.status_code, content=response.json())
    except Exception as e:
        logger.error(f"Search error: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))

# Serve static files (the index.html)
app.mount("/", StaticFiles(directory=".", html=True), name="static")

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)