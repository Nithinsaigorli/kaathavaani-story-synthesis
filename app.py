from flask import Flask, render_template, request
import asyncio
import os
import time
import uuid

from story_processor import process_story
from character_detection import detect_characters
from emotion_detection import detect_emotion
from speech_generator import generate_story_audio
from translation_service import detect_and_translate_to_hindi


app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 1024 * 1024


@app.route("/", methods=["GET", "POST"])
def home():
    analysis = []
    audio_file = None
    error = None
    detected_language = None
    hindi_story = None

    if request.method == "POST":
        story = request.form.get("story", "").strip()

        if not story:
            error = "Please enter a story."
        else:
            try:
                # 1. Detect the input language and translate into Hindi.
                detected_language, hindi_story = detect_and_translate_to_hindi(story)

                # 2. Process the Hindi translation, not the original text.
                sentences = process_story(hindi_story)

                # 3. Detect characters and emotions from Hindi text.
                character_data, characters = detect_characters(sentences)
                emotions = [
                    detect_emotion(item["dialogue"])
                    for item in character_data
                ]

                for index, item in enumerate(character_data):
                    analysis.append({
                        "speaker": item["speaker"],
                        "dialogue": item["dialogue"],
                        "emotion": emotions[index],
                        "gender": item["gender"]
                    })

                # 4. Generate Hindi-only speech.
                filename = f"story_{int(time.time())}_{uuid.uuid4().hex[:6]}.mp3"
                audio_dir = os.path.join(app.root_path, "static", "audio")
                os.makedirs(audio_dir, exist_ok=True)
                output_path = os.path.join(audio_dir, filename)

                asyncio.run(
                    generate_story_audio(character_data, emotions, output_path)
                )
                audio_file = f"audio/{filename}"

            except Exception as e:
                error = f"Could not translate or generate audio: {str(e)}"

    return render_template(
        "index.html",
        analysis=analysis,
        audio_file=audio_file,
        error=error,
        detected_language=detected_language,
        hindi_story=hindi_story
    )


if __name__ == "__main__":
    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    app.run(host=host, port=port, debug=debug, threaded=True)
