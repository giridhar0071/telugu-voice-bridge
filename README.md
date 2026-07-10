# 🎙️ Telugu Voice Bridge

> A production-ready FastAPI microservice that bridges [Vapi](https://vapi.ai) voice AI with [Sarvam AI](https://www.sarvam.ai/) Text-to-Speech — enabling real-time Telugu (`te-IN`) audio synthesis for conversational AI pipelines.

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.111+-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Deployed on Render](https://img.shields.io/badge/Deployed%20on-Render-46E3B7?logo=render&logoColor=white)](https://render.com)
[![CI](https://github.com/giridhar0071/telugu-voice-bridge/actions/workflows/ci.yml/badge.svg)](https://github.com/giridhar0071/telugu-voice-bridge/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 📋 Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Getting Started](#getting-started)
- [API Reference](#api-reference)
- [Deployment](#deployment)
- [Environment Variables](#environment-variables)
- [Contributing](#contributing)
- [License](#license)

---

## Overview

Telugu Voice Bridge acts as a **translation layer** between Vapi's voice AI assistant and Sarvam AI's multilingual TTS engine. When Vapi needs to speak in Telugu, it sends a request to this service, which:

1. Parses the incoming text payload from Vapi's webhook format
2. Forwards it to Sarvam AI's `bulbul:v3` TTS model
3. Returns raw WAV audio bytes directly — no intermediate file storage

This enables building **fully Telugu-speaking AI voice assistants** using modern LLM + TTS pipelines.

---

## Architecture

```
┌─────────────────┐        POST /tts         ┌──────────────────────────┐
│   Vapi Voice AI  │ ──────────────────────► │  Telugu Voice Bridge     │
│  (Orchestrator)  │                          │  FastAPI on Render       │
└─────────────────┘                          └────────────┬─────────────┘
                                                          │
                                               Sarvam AI TTS API
                                               (bulbul:v3, te-IN)
                                                          │
                                               ◄──── WAV audio bytes
```

**Request flow:**
```
Vapi webhook → /tts endpoint → parse text → Sarvam TTS API → decode base64 → return WAV
```

---

## Tech Stack

| Layer | Technology |
|---|---|
| **Runtime** | Python 3.11+ |
| **Web Framework** | FastAPI + Uvicorn |
| **HTTP Client** | HTTPX (async) |
| **TTS Engine** | Sarvam AI `bulbul:v3` |
| **Voice Platform** | Vapi |
| **Deployment** | Render (via `render.yaml`) |
| **Containerization** | Docker |

---

## Getting Started

### Prerequisites

- Python 3.11+
- A [Sarvam AI](https://www.sarvam.ai/) API key
- (Optional) A [Vapi](https://vapi.ai) account to test end-to-end

### Local Setup

```bash
# 1. Clone the repository
git clone https://github.com/giridhar0071/telugu-voice-bridge.git
cd telugu-voice-bridge

# 2. Create a virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
cp .env.example .env
# Edit .env and add your SARVAM_API_KEY

# 5. Run the server
uvicorn main:app --reload --port 8000
```

Visit `http://localhost:8000` — you should see:
```json
{"status": "Telugu voice bridge is running"}
```

### Docker

```bash
docker build -t telugu-voice-bridge .
docker run -p 8000:8000 -e SARVAM_API_KEY=your_key telugu-voice-bridge
```

---

## API Reference

### `GET /`
Health check endpoint.

**Response:**
```json
{"status": "Telugu voice bridge is running"}
```

---

### `POST /tts`
Converts text to Telugu audio.

**Request Body** (Vapi webhook format):
```json
{
  "message": {
    "text": "నమస్కారం, మీకు ఎలా సహాయపడగలను?"
  }
}
```

Also accepts simplified formats:
```json
{ "text": "Hello in Telugu" }
{ "input": "Hello in Telugu" }
```

**Response:**
- Content-Type: `audio/wav`
- Body: Raw WAV audio bytes

**Error Responses:**
| Status | Meaning |
|---|---|
| `200` with empty body | No text found in request |
| `502` | Sarvam AI API error or no audio returned |

---

## Deployment

This project includes a `render.yaml` for one-click deployment on [Render](https://render.com).

### Deploy to Render

1. Fork this repository
2. Go to [render.com](https://render.com) → New → Blueprint
3. Connect your fork
4. Set `SARVAM_API_KEY` in the Render environment variables dashboard
5. Deploy

> The free tier on Render may have cold-start latency (~30s). For production use, upgrade to a paid plan.

---

## Environment Variables

| Variable | Required | Description |
|---|---|---|
| `SARVAM_API_KEY` | ✅ Yes | Your Sarvam AI API subscription key |

See `.env.example` for a template.

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

## License

MIT License — see [LICENSE](LICENSE) for details.
