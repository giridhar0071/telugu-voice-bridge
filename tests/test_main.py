"""Unit tests for Telugu Voice Bridge."""
import pytest
from fastapi.testclient import TestClient
from unittest.mock import AsyncMock, patch, MagicMock
import sys
import os

# Ensure main module is importable
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import app

client = TestClient(app)


def test_health_check():
    """GET / should return running status."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "Telugu voice bridge is running"}


def test_tts_empty_text_returns_empty_audio():
    """POST /tts with no text should return empty audio, not an error."""
    response = client.post("/tts", json={})
    assert response.status_code == 200
    assert response.headers["content-type"] == "audio/wav"
    assert response.content == b""


def test_tts_accepts_vapi_message_format():
    """POST /tts should parse Vapi's nested message.text format."""
    # We mock the httpx call so no real API key is needed
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"audios": ["dGVzdA=="]}  # base64 'test'

    with patch("httpx.AsyncClient.post", new_callable=AsyncMock, return_value=mock_response):
        response = client.post("/tts", json={"message": {"text": "నమస్కారం"}})
        assert response.status_code == 200
        assert response.headers["content-type"] == "audio/wav"


def test_tts_accepts_plain_text_format():
    """POST /tts should accept a simple {text: ...} payload."""
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"audios": ["dGVzdA=="]}

    with patch("httpx.AsyncClient.post", new_callable=AsyncMock, return_value=mock_response):
        response = client.post("/tts", json={"text": "Hello"})
        assert response.status_code == 200
