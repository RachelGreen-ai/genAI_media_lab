from genai_lab.engines.audio.base import AudioEngine
from genai_lab.engines.audio.higgs import HiggsAudioEngine
from genai_lab.engines.audio.kokoro import KokoroAudioEngine
from genai_lab.engines.audio.mock import MockAudioEngine


def get_audio_engine(name: str) -> AudioEngine:
    engines: dict[str, type[AudioEngine]] = {
        "higgs": HiggsAudioEngine,
        "kokoro": KokoroAudioEngine,
        "mock": MockAudioEngine,
    }
    try:
        return engines[name]()
    except KeyError as exc:
        raise ValueError(f"Unknown audio engine: {name}") from exc

