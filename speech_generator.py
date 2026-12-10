import asyncio
import os
import shutil
import subprocess
import tempfile

import edge_tts
from edge_tts.exceptions import NoAudioReceived
from pydub import AudioSegment

from prosody_control import get_prosody


VOICE_MALE = "hi-IN-MadhurNeural"
VOICE_FEMALE = "hi-IN-SwaraNeural"


def _get_ffmpeg_executable():
    """Return a working ffmpeg binary path from PATH or imageio-ffmpeg."""
    system_ffmpeg = shutil.which("ffmpeg")
    if system_ffmpeg:
        return system_ffmpeg
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        return None


def _load_mp3_segment(mp3_path, temp_dir, index, ffmpeg_exe):
    """Load an MP3 clip without requiring ffprobe on the system PATH."""
    if shutil.which("ffprobe") or shutil.which("avprobe"):
        return AudioSegment.from_file(mp3_path, format="mp3")

    if not ffmpeg_exe:
        raise RuntimeError(
            "FFmpeg is required to process synthesized audio. "
            "Install ffmpeg or imageio-ffmpeg."
        )

    wav_path = os.path.join(temp_dir, f"segment_{index}.wav")
    subprocess.run(
        [ffmpeg_exe, "-y", "-i", mp3_path, wav_path],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return AudioSegment.from_wav(wav_path)


async def generate_segment(text, voice, settings, filename):

    communicate = edge_tts.Communicate(
        text=text,
        voice=voice,
        rate=settings["rate"],
        pitch=settings["pitch"],
        volume=settings["volume"]
    )

    await communicate.save(filename)


async def generate_story_audio(
    character_data,
    emotions,
    output_file
):
    ffmpeg_exe = _get_ffmpeg_executable()
    if ffmpeg_exe:
        AudioSegment.converter = ffmpeg_exe

    combined_audio = AudioSegment.empty()
    synthesized_count = 0

    with tempfile.TemporaryDirectory() as temp_dir:

        for index, character in enumerate(character_data):

            dialogue = (character.get("dialogue") or "").strip()
            if not dialogue:
                continue

            gender = character["gender"]
            emotion = emotions[index]
            settings = get_prosody(emotion)

            if gender == "male":
                voice = VOICE_MALE
            else:
                voice = VOICE_FEMALE

            filename = os.path.join(
                temp_dir,
                f"segment_{index}.mp3"
            )

            try:
                await generate_segment(
                    dialogue,
                    voice,
                    settings,
                    filename
                )
            except NoAudioReceived:
                continue

            audio = _load_mp3_segment(filename, temp_dir, index, ffmpeg_exe)
            combined_audio += audio
            synthesized_count += 1

            # Add a short pause between sentences
            combined_audio += AudioSegment.silent(
                duration=400
            )

    if synthesized_count == 0:
        raise ValueError(
            "No speakable dialogue was found to synthesize audio."
        )

    output_dir = os.path.dirname(os.path.abspath(output_file))
    os.makedirs(output_dir, exist_ok=True)

    combined_audio.export(
        output_file,
        format="mp3"
    )

    return output_file
