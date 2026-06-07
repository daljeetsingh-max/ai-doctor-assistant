"""
AI Doctor Assistant — Multimodal Diagnostic Tool (educational demo).

A Gradio web app that ties the pipeline together:
    voice  --Whisper-->  text  +  image  --LLaMA-->  analysis  --ElevenLabs-->  speech

Run:
    python app.py
then open the local URL Gradio prints (e.g. http://127.0.0.1:7860).
"""

from __future__ import annotations

import gradio as gr

from src import config
from src.transcription import transcribe_audio
from src.analysis import analyze_symptoms
from src.tts import text_to_speech


def run_pipeline(audio_path, image_path, typed_text):
    """Transcribe voice, combine with typed text, analyze with the image, speak."""
    spoken = transcribe_audio(audio_path)
    symptoms = " ".join(part for part in [spoken, typed_text] if part).strip()

    analysis = analyze_symptoms(symptoms, image_path)
    speech_path = text_to_speech(analysis)

    transcript_display = symptoms or "(nothing captured yet)"
    return transcript_display, analysis, speech_path


def build_ui() -> gr.Blocks:
    with gr.Blocks(title="AI Doctor Assistant") as demo:
        gr.Markdown("# 🩺 AI Doctor Assistant — Multimodal Diagnostic Tool")
        gr.Markdown(f"> {config.DISCLAIMER}")

        with gr.Row():
            with gr.Column():
                audio_in = gr.Audio(
                    sources=["microphone", "upload"], type="filepath",
                    label="Describe your symptoms (voice)")
                text_in = gr.Textbox(
                    label="…or type your symptoms", lines=3,
                    placeholder="e.g. I've had a sore throat and mild fever for two days")
                image_in = gr.Image(
                    type="filepath", label="Optional: add a photo of a visible symptom")
                submit = gr.Button("Analyze", variant="primary")
            with gr.Column():
                transcript_out = gr.Textbox(label="What we heard", lines=3)
                analysis_out = gr.Textbox(label="General information (not a diagnosis)",
                                          lines=10)
                audio_out = gr.Audio(label="Spoken response")

        submit.click(
            run_pipeline,
            inputs=[audio_in, image_in, text_in],
            outputs=[transcript_out, analysis_out, audio_out],
        )
        gr.Markdown(f"---\n{config.DISCLAIMER}")
    return demo


if __name__ == "__main__":
    build_ui().launch()
