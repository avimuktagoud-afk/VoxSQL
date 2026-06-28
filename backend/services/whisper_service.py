"""
Placeholder for offline speech-to-text.

Later replace with:
- whisper.cpp
- faster-whisper
- Vosk
"""

from pathlib import Path


def transcribe_audio(audio_path: str) -> str:
    """
    Dummy transcription.
    """

    if not Path(audio_path).exists():
        raise FileNotFoundError("Audio file not found.")

    # Placeholder
    return "show all students"


if __name__ == "__main__":

    print(
        "Whisper service placeholder."
    )