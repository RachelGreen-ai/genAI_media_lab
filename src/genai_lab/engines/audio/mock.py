import wave
from math import pi, sin
from pathlib import Path

from genai_lab.engines.audio.base import AudioEngine
from genai_lab.schemas import AudioJob


class MockAudioEngine(AudioEngine):
    """Tiny deterministic WAV generator for pipeline tests before models are installed."""

    name = "mock"

    def synthesize(self, job: AudioJob) -> Path:
        output_path = job.output_path
        output_path.parent.mkdir(parents=True, exist_ok=True)
        sample_rate = 24000
        duration_seconds = max(1.0, min(8.0, len(job.text) / 24))
        frames = int(sample_rate * duration_seconds)
        amplitude = 7000
        frequency = 440

        with wave.open(str(output_path), "w") as wav:
            wav.setnchannels(1)
            wav.setsampwidth(2)
            wav.setframerate(sample_rate)
            for i in range(frames):
                value = int(amplitude * sin(2 * pi * frequency * (i / sample_rate)))
                wav.writeframesraw(value.to_bytes(2, byteorder="little", signed=True))

        return output_path

