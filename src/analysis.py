"""
Symptom analysis using a multimodal LLaMA model on the Groq API.

Accepts the patient's described symptoms (text) and, optionally, an image
(e.g. a photo of a visible symptom). Returns general, non-diagnostic information
that always routes the user to a licensed professional. See config.SYSTEM_PROMPT.
"""

from __future__ import annotations

import base64
import mimetypes

from . import config


def _encode_image(image_path: str) -> str:
    """Read an image file and return a base64 data URI for the vision model."""
    mime, _ = mimetypes.guess_type(image_path)
    mime = mime or "image/jpeg"
    with open(image_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("utf-8")
    return f"data:{mime};base64,{b64}"


def analyze_symptoms(symptoms_text: str, image_path: str | None = None) -> str:
    """Return general health information for the given symptoms and optional image."""
    if not symptoms_text and not image_path:
        return "Please describe your symptoms by voice or text, and/or add an image."

    if not config.GROQ_API_KEY:
        return ("[Analysis unavailable: set GROQ_API_KEY in your .env to enable the "
                "LLaMA model. " + config.DISCLAIMER + "]")

    try:
        from groq import Groq

        client = Groq(api_key=config.GROQ_API_KEY)

        user_content: list[dict] = [{
            "type": "text",
            "text": symptoms_text or "Please look at the attached image.",
        }]
        if image_path:
            user_content.append({
                "type": "image_url",
                "image_url": {"url": _encode_image(image_path)},
            })

        completion = client.chat.completions.create(
            model=config.VISION_MODEL,
            messages=[
                {"role": "system", "content": config.SYSTEM_PROMPT},
                {"role": "user", "content": user_content},
            ],
            temperature=0.3,
            max_tokens=600,
        )
        return completion.choices[0].message.content.strip()
    except Exception as exc:  # noqa: BLE001
        return f"[Analysis error: {exc}]"
