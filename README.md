# Kaathavaani — Hindi Story AI Synthesis

Kaathavaani is a Flask web application that transforms multilingual written stories into expressive, multi-voice Hindi audio narratives.

## Features
- **Multilingual Input & Hindi Translation:** Detects source languages (with direct Devanagari script matching for Hindi) and translates stories into Hindi while preserving `Character: Dialogue` prefixes.
- **Character & Gender Detection:** Parses speaker dialogues, assigns male/female voice roles using built-in Hindi character lexicons (with a `Narrator` fallback), and splits text on Hindi (`।`) and English punctuation.
- **Emotion-Aware Prosody Control:** Classifies each line into `happy`, `sad`, `angry`, `fear`, or `neutral` emotions and adjusts speech rate, pitch, and volume accordingly.
- **Neural Hindi Voice Synthesis:** Generates segment audio via Microsoft Edge TTS (`hi-IN-MadhurNeural` and `hi-IN-SwaraNeural`) and stitches them with `pydub` and `ffmpeg` into a downloadable MP3 file.
- **Interactive Dashboard:** Displays detected language, Hindi translation preview, speaker/emotion analytics cards, an inline HTML5 audio player, and MP3 download.

## Tech Stack
Python · Flask · Gunicorn · Edge TTS · Pydub · FFmpeg (`imageio-ffmpeg`) · Langdetect · Deep Translator
