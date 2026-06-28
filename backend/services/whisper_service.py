"""
Placeholder for offline speech-to-text.

Later replace with:
- whisper.cpp
- faster-whisper
- Vosk
"""

from pathlib import Path
from typing import Any


def transcribe_audio(audio_file: Any) -> str:
    """
    Offline placeholder transcription.

    Accepts either a path or Streamlit/FastAPI uploaded-file object so local demos
    do not crash while a real offline speech-to-text engine is not configured.
    """

    if isinstance(audio_file, (str, Path)):
        if not Path(audio_file).exists():
            raise FileNotFoundError("Audio file not found.")
    elif hasattr(audio_file, "read"):
        current_position = audio_file.tell() if hasattr(audio_file, "tell") else None
        content = audio_file.read()
        if current_position is not None and hasattr(audio_file, "seek"):
            audio_file.seek(current_position)
        if not content:
            raise ValueError("Uploaded audio file is empty.")

    # Placeholder until a CPU-only offline STT engine is connected.
    return "show all students"


if __name__ == "__main__":

    print(
        "Whisper service placeholder."
    )
