"""Groq-powered English writing and speaking evaluation utilities."""

import json
import os
import re

import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# Models available on Groq's Free plan at the time this project was updated.
CHAT_MODEL = os.getenv("GROQ_CHAT_MODEL", "openai/gpt-oss-20b")
TRANSCRIPTION_MODEL = os.getenv("GROQ_STT_MODEL", "whisper-large-v3")


def get_groq_api_key() -> str:
    """Resolve the API key from session state, environment, or Streamlit Secrets."""
    key = st.session_state.get("GROQ_API_KEY") or os.environ.get("GROQ_API_KEY")
    if key:
        return str(key).strip()

    try:
        key = st.secrets.get("GROQ_API_KEY", "")
        if key:
            return str(key).strip()
    except Exception:
        # Streamlit raises when no secrets file/configuration exists.
        pass
    return ""


def get_groq_client():
    api_key = get_groq_api_key()
    if not api_key:
        return None, (
            "GROQ_API_KEY belum ditemukan. Masukkan Groq API Key pada halaman "
            "Settings atau konfigurasi Streamlit Secrets."
        )
    try:
        return Groq(api_key=api_key), None
    except Exception as exc:
        return None, str(exc)


def _parse_json_response(content: str) -> dict:
    """Parse a JSON object, tolerating common Markdown code fences."""
    if not content or not content.strip():
        raise ValueError("Model mengembalikan respons kosong.")

    cleaned = content.strip()
    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    try:
        parsed = json.loads(cleaned)
    except json.JSONDecodeError:
        # Recover the first JSON object if the model adds surrounding text.
        match = re.search(r"\{.*\}", cleaned, flags=re.DOTALL)
        if not match:
            raise ValueError("Respons AI bukan JSON yang valid.")
        parsed = json.loads(match.group(0))

    if not isinstance(parsed, dict):
        raise ValueError("Format hasil evaluasi tidak sesuai.")

    for score_key in (
        "grammar_score", "vocabulary_score", "coherence_score",
        "fluency_score", "overall_score",
    ):
        if score_key in parsed:
            try:
                parsed[score_key] = max(0, min(100, round(float(parsed[score_key]))))
            except (TypeError, ValueError):
                parsed[score_key] = 0
    parsed["feedback"] = str(parsed.get("feedback", "Tidak ada feedback."))
    return parsed


def _evaluate(prompt: str, required_scores: tuple[str, ...]) -> dict:
    client, error = get_groq_client()
    if client is None:
        return {"error": error}

    try:
        response = client.chat.completions.create(
            model=CHAT_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an expert English language teacher and evaluator. "
                        "Be fair, constructive, specific, and encouraging. "
                        "Return only a valid JSON object."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
            response_format={"type": "json_object"},
            temperature=0.2,
        )
        content = response.choices[0].message.content or ""
        result = _parse_json_response(content)

        missing = [key for key in required_scores if key not in result]
        if missing:
            return {"error": "Respons AI tidak memiliki field: " + ", ".join(missing)}
        return result
    except Exception as exc:
        return {"error": str(exc)}


def evaluate_writing(text: str):
    """Evaluate English writing using Groq chat completions."""
    if not text or not text.strip():
        return {"error": "Teks belum diisi."}

    prompt = f"""
Evaluate the English writing below as work by an English learner.
Give integer scores from 0 to 100 for grammar, vocabulary, coherence, and overall quality.
Assess grammar accuracy, range and appropriateness of vocabulary, organization,
clarity, and logical flow. Provide actionable feedback with strengths and areas to improve.

Writing:
<writing>
{text}
</writing>

Return exactly this JSON structure:
{{
  "grammar_score": 0,
  "vocabulary_score": 0,
  "coherence_score": 0,
  "overall_score": 0,
  "feedback": "Constructive feedback"
}}
"""
    return _evaluate(
        prompt,
        ("grammar_score", "vocabulary_score", "coherence_score", "overall_score", "feedback"),
    )


def speech_to_text(audio_file_path: str):
    """Transcribe English audio using Groq Whisper."""
    client, error = get_groq_client()
    if client is None:
        return {"error": error}
    if not audio_file_path or not os.path.isfile(audio_file_path):
        return {"error": "File audio tidak ditemukan."}

    try:
        with open(audio_file_path, "rb") as audio_file:
            transcription = client.audio.transcriptions.create(
                model=TRANSCRIPTION_MODEL,
                file=audio_file,
                response_format="text",
                language="en",
                temperature=0.0,
            )
        transcript = transcription if isinstance(transcription, str) else getattr(transcription, "text", str(transcription))
        return {"transcript": transcript.strip()}
    except Exception as exc:
        return {"error": str(exc)}


def evaluate_speaking(transcript: str):
    """Evaluate an English speaking transcript using Groq chat completions."""
    if not transcript or not transcript.strip():
        return {"error": "Transkrip kosong. Pastikan audio berhasil ditranskripsi."}

    prompt = f"""
Evaluate this transcript from an English learner speaking aloud.
Give integer scores from 0 to 100 for grammar, vocabulary, fluency, and overall performance.
Consider that natural speech may contain fillers, repetitions, and self-corrections.
Do not penalize these as heavily as errors in formal writing. Assess clarity, sentence
formation, vocabulary range, flow, and ease of understanding. Give actionable feedback.

Speaking transcript:
<transcript>
{transcript}
</transcript>

Return exactly this JSON structure:
{{
  "grammar_score": 0,
  "vocabulary_score": 0,
  "fluency_score": 0,
  "overall_score": 0,
  "feedback": "Constructive feedback"
}}
"""
    return _evaluate(
        prompt,
        ("grammar_score", "vocabulary_score", "fluency_score", "overall_score", "feedback"),
    )
