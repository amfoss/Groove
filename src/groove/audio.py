from pathlib import Path

import librosa
import numpy as np


def load_audio(file_path: str | Path) -> tuple[np.ndarray, int]:
    """Load audio as mono while preserving its original sample rate."""

    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(f"Audio file not found: {path}")

    audio, sample_rate = librosa.load(path, sr=None, mono=True)

    if audio.size == 0:
        raise ValueError(f"Audio file is empty: {path}")

    return audio, sample_rate


def get_audio_metadata(audio: np.ndarray, sample_rate: int) -> dict:
    """Return basic metadata about loaded audio."""

    return {
        "duration_seconds": round(len(audio) / sample_rate, 2),
        "sample_rate": sample_rate,
        "channels": 1,
        "samples": len(audio),
    }