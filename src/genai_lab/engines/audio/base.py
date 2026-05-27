from abc import ABC, abstractmethod
from pathlib import Path

from genai_lab.schemas import AudioJob


class AudioEngine(ABC):
    """Contract shared by all audio engines."""

    name: str

    @abstractmethod
    def synthesize(self, job: AudioJob) -> Path:
        """Generate audio and return the output path."""

