from fastapi import FastAPI, Request
from fastapi.responses import Response
import httpx
import os
import base64

app = FastAPI()

SARVAM_API_KEY = os.getenv("SARVAM_API_KEY")
SARVAM_TTS_URL = "https://api.sarvam.ai/text-to-speech"

@app.get("/")
async def root():
    return {"status": "Telugu voice bridge is running"}

@app.post("/tts")
async def tts(request: Request):
    body = await request.json()
    text = body.get("message", {}).get("text", "") or body.get("text", "")
    
    if not text:
        return Response(content=b"", media_type="audio/wav")
    
    payload = {
        "inputs": [text],
        "target_language_code": "te-IN",
        "speaker": "anushka",
        "model": "bulbul:v2",
        "pitch": 0,
        "pace": 0.85,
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
        data = response.json()
        audio_b64 = data["audios"][0]
        audio_bytes = base64.b64decode(audio_b64)
    
    return Response(content=audio_bytes, media_type="audio/wav")
