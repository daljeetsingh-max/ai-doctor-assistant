"""
Text-to-speech for the assistant's spoken reply.

Primary: ElevenLabs (natural-sounding, needs ELEVENLABS_API_KEY).
Fallback: gTTS (free, no key, needs internet) so the app still talks without an
ElevenLabs account.

Returns the path to a generated audio file, or None if speech couldn't be made.
"""

from __future__ import annotations

import tempfile

from . import config


def _output_path(suffix: str) -> str:
    fd = tempfile.NamedTemporaryFile(delete=False, suffix=suffix)
    fd.close()
    return fd.name


def _elevenlabs_tts(text: str) -> str | None:
    try:
        from elevenlabs.client import ElevenLabs

        client = ElevenLabs(api_key=config.ELEVENLABS_API_KEY)
        audio = client.text_to_speech.convert(
            voice_id=config.ELEVENLABS_VOICE_ID,
            model_id=config.ELEVENLABS_TTS_MODEL,
            text=text,
            output_format="mp3_44100_128",
        )
        out = _output_path(".mp3")
        with open(out, "wb") as f:
            for chunk in audio:
                if chunk:
                    f.write(chunk)
        return out
    except Exception:  # noqa: BLE001 - fall through to gTTS
        return None


def _gtts_fallback(text: str) -> str | None:
    try:
        from gtts import gTTS

        out = _output_path(".mp3")
        gTTS(text=text).save(out)
        return out
    except Exception:  # noqa: BLE001
        return None


def text_to_speech(text: str) -> str | None:
    """Convert text to an audio file. Tries ElevenLabs, then gTTS."""
    if not text:
        return None
    if config.ELEVENLABS_API_KEY:
        path = _elevenlabs_tts(text)
        if path:
            return path
    return _gtts_fallback(text)
