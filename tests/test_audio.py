
import tempfile
import unittest
from pathlib import Path

import librosa
import numpy as np
import soundfile as sf

from groove.audio import load_audio, get_audio_metadata
from groove.analysis import analyze_beats, calculate_rms
from groove.alignment import compare_beats, calculate_tempo_ratio


class TestAudio(unittest.TestCase):

    def setUp(self):
        self.sample_rate = 22050
        self.audio = np.zeros(self.sample_rate * 4, dtype=np.float32)

    def test_load_audio(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "test.wav"
            sf.write(path, self.audio, self.sample_rate)

            audio, sr = load_audio(path)

            self.assertEqual(sr, self.sample_rate)
            self.assertEqual(len(audio), len(self.audio))

    def test_missing_audio_file(self):
        with self.assertRaises(FileNotFoundError):
            load_audio("nonexistent.wav")

    def test_audio_metadata(self):
        metadata = get_audio_metadata(self.audio, self.sample_rate)

        self.assertEqual(metadata["duration_seconds"], 4.0)
        self.assertEqual(metadata["sample_rate"], self.sample_rate)
        self.assertEqual(metadata["channels"], 1)
        self.assertEqual(metadata["samples"], len(self.audio))

    def test_empty_audio_metadata(self):
        metadata = get_audio_metadata(np.array([]), self.sample_rate)
        self.assertEqual(metadata["duration_seconds"], 0.0)

    def test_analyze_beats(self):
        click_track = np.zeros(self.sample_rate * 8, dtype=np.float32)

        for position in range(0, len(click_track), self.sample_rate // 2):
            click_track[position:position + 100] = 1.0

        result = analyze_beats(click_track, self.sample_rate)

        self.assertGreater(result["bpm"], 0)
        self.assertGreaterEqual(result["beat_count"], 0)
        self.assertEqual(len(result["beat_times"]), result["beat_count"])

    def test_empty_beat_analysis(self):
        with self.assertRaises(ValueError):
            analyze_beats(np.array([]), self.sample_rate)

    def test_calculate_rms(self):
        result = calculate_rms(np.ones(4096, dtype=np.float32))

        self.assertGreater(result["mean_rms"], 0)
        self.assertGreater(result["max_rms"], 0)
        self.assertTrue(np.all(result["rms"] >= 0))

    def test_empty_rms(self):
        with self.assertRaises(ValueError):
            calculate_rms(np.array([]))

    def test_compare_beats(self):
        beats_a = np.array([1.0, 2.0, 3.0])
        beats_b = np.array([0.5, 1.5, 2.5])

        result = compare_beats(beats_a, beats_b)

        np.testing.assert_allclose(result["offsets"], [0.5, 0.5, 0.5])
        self.assertAlmostEqual(result["mean_offset"], 0.5)

    def test_empty_beat_comparison(self):
        with self.assertRaises(ValueError):
            compare_beats(np.array([]), np.array([1.0]))

    def test_tempo_ratio(self):
        self.assertAlmostEqual(calculate_tempo_ratio(120, 100), 1.2)

    def test_invalid_tempo(self):
        with self.assertRaises(ValueError):
            calculate_tempo_ratio(0, 100)


if __name__ == "__main__":
    unittest.main()
