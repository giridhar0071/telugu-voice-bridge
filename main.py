from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import Response
import httpx
import os
import base64
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()

SARVAM_API_KEY = os.getenv("SARVAM_API_KEY")
SARVAM_TTS_URL = "https://api.sarvam.ai/text-to-speech"

@app.get("/")
async def root():
    return {"status": "Telugu voice bridge is running"}

@app.post("/tts")
async def tts(request: Request):
    body = await request.json()
    logger.info(f"Incoming request body keys: {list(body.keys())}")
    
    text = (
        body.get("message", {}).get("text")
        or body.get("text")
        or body.get("input")
        or ""
    )
    
    if not text:
        logger.warning("No text found in request")
        return Response(content=b"", media_type="audio/wav")
    
    logger.info(f"Generating TTS for: {text[:80]}")
    
    payload = {
        "inputs": [text],
        "target_language_code": "te-IN",
        "speaker": "manisha",
        "model": "bulbul:v2",
        "pitch": 0,
        "pace": 0.9,
        "loudness": 1.2,
        "speech_sample_rate": 22050,
        "enable_preprocessing": True
    }
    
    headers = {
        "api-subscription-key": SARVAM_API_KEY,
        "Content-Type": "application/json"
    }
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.post(SARVAM_TTS_URL, json=payload, headers=headers)
        
        if response.status_code != 200:
            logger.error(f"Sarvam API error {response.status_code}: {response.text}")
            raise HTTPException(status_code=502, detail=f"Sarvam error: {response.text}")
        
        data = response.json()
        logger.info(f"Sarvam response keys: {list(data.keys())}")
        
        audio_b64 = None
        if "audios" in data and data["audios"]:
            audio_b64 = data["audios"][0]
        elif "audio" in data:
            audio_b64 = data["audio"]
        elif "output" in data:
            audio_b64 = data["output"]
        
        if not audio_b64:
            logger.error(f"No audio in Sarvam response: {data}")
            raise HTTPException(status_code=502, detail="No audio in Sarvam response")
        
        audio_bytes = base64.b64decode(audio_b64)
        logger.info(f"Returning {len(audio_bytes)} bytes of audio")
    
    return Response(content=audio_bytes, media_type="audio/wav")
