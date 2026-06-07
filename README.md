# AI Doctor Assistant — Multimodal Diagnostic Tool

A multimodal AI assistant that interprets described symptoms through **voice and
image** inputs and replies with **spoken, easy-to-understand general health
information**. It chains three AI services into one pipeline:

**Whisper** (speech → text) → **LLaMA** (symptom + image analysis) → **ElevenLabs TTS** (text → natural voice)

**Tech:** Python, Whisper, LLaMA, ElevenLabs TTS (served via the Groq API + ElevenLabs), Gradio UI

![Pipeline](docs/architecture.png)

---

> ⚠️ **Educational demo only.** This project is a software-engineering portfolio
> piece. It does **not** provide medical diagnosis or treatment and is **not** a
> substitute for a licensed healthcare professional. For any medical concern,
> consult a doctor; in an emergency, call your local emergency number. These
> safeguards are built into the app's UI and the model's instructions.

---

## How it works

1. **Voice input** is transcribed to text with **Whisper** (`whisper-large-v3-turbo` on Groq) — `src/transcription.py`.
2. The text (plus any **image** of a visible symptom) is sent to a **multimodal LLaMA** model (`llama-4-scout` on Groq), constrained by a safety system prompt that gives general information only and always routes the user to a clinician — `src/analysis.py`.
3. The reply is spoken aloud with **ElevenLabs TTS**, falling back to the free **gTTS** voice if no ElevenLabs key is set — `src/tts.py`.
4. Everything is wired into a simple **Gradio** web interface — `app.py`.

## Quick start

```bash
# 1. from the project root, set up a virtual environment
python3 -m venv .venv
source .venv/bin/activate        # macOS / Linux
pip install -r requirements.txt

# 2. add your API keys
cp .env.example .env
#    then open .env and paste in your keys (see "API keys" below)

# 3. run the app
python app.py
#    open the local URL it prints (e.g. http://127.0.0.1:7860)
```

## API keys

Both have free tiers and the app degrades gracefully if a key is missing.

- **Groq** (required for Whisper + LLaMA): create a free key at <https://console.groq.com/keys> and put it in `.env` as `GROQ_API_KEY`.
- **ElevenLabs** (optional, for natural voice): create a key at <https://elevenlabs.io> and set `ELEVENLABS_API_KEY`. Without it, the app uses the free gTTS voice instead.

Model names can change over time; if Groq updates its catalog, adjust `WHISPER_MODEL` / `VISION_MODEL` in `src/config.py` to a current model from <https://console.groq.com/docs/models>.

## Project layout

```
ai-doctor-assistant/
├── app.py                  # Gradio web app (entry point)
├── src/
│   ├── config.py           # keys, model names, safety prompt + disclaimer
│   ├── transcription.py    # Whisper speech-to-text (Groq)
│   ├── analysis.py         # multimodal LLaMA symptom analysis (Groq)
│   └── tts.py              # ElevenLabs TTS with gTTS fallback
├── tests/test_smoke.py     # import + graceful-degradation tests
├── docs/architecture.png   # pipeline diagram
├── .env.example            # template for API keys
└── requirements.txt
```

## Tests

```bash
python -m pytest -q
```

The smoke tests confirm the modules import and behave safely without API keys
(no external calls are made during testing).

## License

MIT — see [LICENSE](LICENSE).
