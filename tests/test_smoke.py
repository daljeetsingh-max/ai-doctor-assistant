"""
Smoke tests: confirm modules import and degrade gracefully without API keys.
These do NOT call any external API.

Run:  python -m pytest -q
"""

from src import config
from src.transcription import transcribe_audio
from src.analysis import analyze_symptoms
from src.tts import text_to_speech


def test_config_has_prompt_and_disclaimer():
    assert "not a diagnosis" in config.SYSTEM_PROMPT.lower()
    assert config.DISCLAIMER


def test_transcribe_empty_returns_empty():
    assert transcribe_audio(None) == ""


def test_analyze_without_input_prompts_user():
    msg = analyze_symptoms("", None)
    assert "describe your symptoms" in msg.lower()


def test_tts_empty_returns_none():
    assert text_to_speech("") is None
