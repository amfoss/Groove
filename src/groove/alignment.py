import numpy as np


def compare_beats(
    beats_a: np.ndarray,
    beats_b: np.ndarray
) -> dict:
    """Compare corresponding beat timestamps from two tracks."""

    if len(beats_a) == 0 or len(beats_b) == 0:
        raise ValueError("Both tracks must contain detected beats.")

    count = min(len(beats_a), len(beats_b))

    offsets = beats_a[:count] - beats_b[:count]

    return {
        "offsets": offsets,
        "mean_offset": float(np.mean(offsets)),
        "std_offset": float(np.std(offsets)),
        "min_offset": float(np.min(offsets)),
        "max_offset": float(np.max(offsets)),
    }


def calculate_tempo_ratio(bpm_a: float, bpm_b: float) -> float:
    """Calculate the tempo ratio required to match two tracks."""

    if bpm_a <= 0 or bpm_b <= 0:
        raise ValueError("BPM values must be positive.")

    return bpm_a / bpm_b