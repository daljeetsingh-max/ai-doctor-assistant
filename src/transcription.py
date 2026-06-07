"""
Speech-to-text using Whisper, served via the Groq API.

Takes an audio file path (the patient describing their symptoms out loud) and
returns the transcribed text.
"""

from __future__ import annotations

from . import config


def transcribe_audio(audio_path: str | None) -> str:
    """Transcribe spoken symptoms to text. Returns a message if unavailable."""
    if not audio_path:
        return ""

    if not config.GROQ_API_KEY:
        return ("[Voice transcription unavailable: set GROQ_API_KEY in your .env "
                "to enable Whisper.]")

    try:
        from groq import Groq

        client = Groq(api_key=config.GROQ_API_KEY)
        with open(audio_path, "rb") as f:
            result = client.audio.transcriptions.create(
                file=(audio_path, f.read()),
                model=config.WHISPER_MODEL,
            )
        return (result.text or "").strip()
    except Exception as exc:  # noqa: BLE001 - surface any error to the UI
        return f"[Transcription error: {exc}]"
