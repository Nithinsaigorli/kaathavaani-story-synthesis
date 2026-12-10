from langdetect import detect, LangDetectException
from deep_translator import GoogleTranslator
import re
import requests

LANGUAGE_NAMES = {
    "en": "English", "hi": "Hindi", "bn": "Bengali",
    "ta": "Tamil", "te": "Telugu", "mr": "Marathi",
    "gu": "Gujarati", "pa": "Punjabi", "ur": "Urdu",
    "fr": "French", "es": "Spanish", "de": "German",
    "it": "Italian", "pt": "Portuguese", "ar": "Arabic",
    "ja": "Japanese", "ko": "Korean", "zh-cn": "Chinese"
}

_TRANSLATE_ENDPOINT = "https://translate.googleapis.com/translate_a/single"


def _translate_line(text, session):
    """Translate a single line to Hindi, falling back if a provider rate-limits."""
    cleaned = text.strip()
    if not cleaned:
        return ""

    try:
        response = session.get(
            _TRANSLATE_ENDPOINT,
            params={
                "client": "gtx",
                "sl": "auto",
                "tl": "hi",
                "dt": "t",
                "q": cleaned,
            },
            timeout=15,
        )
        if response.ok:
            payload = response.json()
            if payload and payload[0]:
                translated = "".join(
                    segment[0] for segment in payload[0] if segment and segment[0]
                ).strip()
                if translated:
                    return translated
    except Exception:
        pass

    return GoogleTranslator(source="auto", target="hi").translate(cleaned)


def detect_language(text):
    # Hindi's Devanagari script can be identified directly, avoiding
    # unreliable language detection on short Hindi stories.
    if re.search(r"[\u0900-\u097F]", text):
        return "hi"
    try:
        return detect(text)
    except LangDetectException:
        raise ValueError(
            "The language could not be identified. Please enter a longer story."
        )


def translate_to_hindi(text, source_language):
    if source_language == "hi":
        return text

    # Translate line by line. Keep a leading speaker label such as
    # "Alice: " unchanged so character detection can still identify it.
    translated_lines = []
    with requests.Session() as session:
        for line in text.splitlines():
            if not line.strip():
                translated_lines.append("")
                continue

            match = re.match(r"^([^:：]{1,40}[:：]\s*)(.*)$", line)
            if match:
                speaker_prefix, dialogue = match.groups()
                translated = _translate_line(dialogue, session) if dialogue.strip() else ""
                translated_lines.append(speaker_prefix + translated)
            else:
                translated_lines.append(_translate_line(line, session))

    return "\n".join(translated_lines)


def detect_and_translate_to_hindi(text):
    code = detect_language(text)
    language_name = LANGUAGE_NAMES.get(code, code.upper())
    hindi_text = translate_to_hindi(text, code)
    if not hindi_text.strip():
        raise ValueError("Hindi translation was empty. Please try another story.")
    return language_name, hindi_text
