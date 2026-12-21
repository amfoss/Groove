import librosa
import numpy as np


def analyze_beats(audio: np.ndarray, sample_rate: int) -> dict:
    """Detect tempo and beat positions in an audio signal."""

    if audio.size == 0:
        raise ValueError("Audio signal is empty.")

    tempo, beat_frames = librosa.beat.beat_track(
        y=audio,
        sr=sample_rate
    )

    beat_times = librosa.frames_to_time(
        beat_frames,
        sr=sample_rate
    )

    return {
        "bpm": round(float(np.asarray(tempo).item()), 2),
        "beat_frames": beat_frames,
        "beat_times": beat_times,
        "beat_count": len(beat_times),
    }


def calculate_rms(audio: np.ndarray) -> dict:
    """Calculate RMS energy across audio frames."""

    if audio.size == 0:
        raise ValueError("Audio signal is empty.")

    rms = librosa.feature.rms(
        y=audio,
        frame_length=2048,
        hop_length=512
    )[0]

    return {
        "rms": rms,
        "mean_rms": float(np.mean(rms)),
        "max_rms": float(np.max(rms)),
    }