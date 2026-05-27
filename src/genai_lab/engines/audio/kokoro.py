from pathlib import Path

from genai_lab.engines.audio.base import AudioEngine
from genai_lab.schemas import AudioJob


class KokoroAudioEngine(AudioEngine):
    """Adapter placeholder for the Kokoro Python runtime."""

    name = "kokoro"

    def synthesize(self, job: AudioJob) -> Path:
        try:
            import soundfile as sf  # type: ignore
            from kokoro import KPipeline  # type: ignore
        except ImportError as exc:
            raise RuntimeError(
                "Kokoro is not installed yet. Install the Kokoro runtime, or use "
                "`--engine mock` to test the pipeline without a model."
            ) from exc

        lang_code = _kokoro_lang_code(job.voice.language)
        pipeline = KPipeline(lang_code=lang_code)
        output_path = job.output_path
        output_path.parent.mkdir(parents=True, exist_ok=True)

        chunks = pipeline(job.text, voice=job.voice.speaker)
        audio_parts = []
        sample_rate = 24000
        for chunk in chunks:
            if isinstance(chunk, tuple) and len(chunk) >= 3:
                audio_parts.append(chunk[2])
            elif hasattr(chunk, "audio"):
                audio_parts.append(chunk.audio)

        if not audio_parts:
            raise RuntimeError("Kokoro returned no audio chunks.")

        if len(audio_parts) == 1:
            audio = audio_parts[0]
        else:
            import numpy as np  # type: ignore

            audio = np.concatenate(audio_parts)

        sf.write(output_path, audio, sample_rate)
        return output_path


def _kokoro_lang_code(language: str) -> str:
    normalized = language.lower()
    return {
        "en-us": "a",
        "en": "a",
        "en-gb": "b",
        "ja": "j",
        "zh": "z",
        "es": "e",
        "fr": "f",
        "hi": "h",
        "it": "i",
        "pt-br": "p",
    }.get(normalized, "a")
