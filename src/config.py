"""
Central configuration: API keys, model names, the medical-safety system prompt,
and the disclaimer shown everywhere.

API keys are read from environment variables (see .env.example). Nothing here
will crash if a key is missing — the individual modules degrade gracefully so the
app still launches for demonstration.
"""

from __future__ import annotations

import os

from dotenv import load_dotenv

load_dotenv()  # loads variables from a local .env file if present

# --- API keys (set these in your .env) ------------------------------------ #
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY", "")

# --- Model identifiers (verify against current Groq docs if they change) --- #
# Speech-to-text (Whisper on Groq):
WHISPER_MODEL = "whisper-large-v3-turbo"
# Multimodal LLaMA that accepts both text and images (symptom + photo analysis):
VISION_MODEL = "meta-llama/llama-4-scout-17b-16e-instruct"

# --- ElevenLabs voice ------------------------------------------------------ #
ELEVENLABS_VOICE_ID = os.getenv("ELEVENLABS_VOICE_ID", "EXAVITQu4vr4xnSDxMaL")  # "Sarah"
ELEVENLABS_TTS_MODEL = "eleven_multilingual_v2"

# --- Safety -------------------------------------------------------------- #
DISCLAIMER = (
    "⚠️  EDUCATIONAL DEMO ONLY. This tool does NOT provide medical diagnosis or "
    "treatment and is not a substitute for a licensed healthcare professional. "
    "If you have a medical concern, contact a doctor. In an emergency, call your "
    "local emergency number immediately."
)

# The system prompt deliberately constrains the model to safe, non-diagnostic,
# general information and always routes the user to a real clinician.
SYSTEM_PROMPT = (
    "You are an educational health-information assistant for a portfolio demo. "
    "You are NOT a doctor and must never claim to be. Given a description of "
    "symptoms and optionally an image, you may: (1) describe in general terms "
    "what the information could relate to, (2) suggest general, well-established "
    "self-care or when to seek care, and (3) ALWAYS recommend consulting a "
    "licensed healthcare professional for any diagnosis or treatment. "
    "Do NOT give a definitive diagnosis, prescribe medication, or state certainty "
    "about any condition. Keep responses concise, calm, and easy to understand. "
    "If symptoms sound potentially serious or urgent (e.g. chest pain, difficulty "
    "breathing, severe bleeding, stroke signs), advise seeking emergency care "
    "immediately. Begin every response by reminding the user this is general "
    "information, not a diagnosis."
)
