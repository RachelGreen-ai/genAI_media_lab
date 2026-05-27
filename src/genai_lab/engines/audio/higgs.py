from pathlib import Path

from genai_lab.engines.audio.base import AudioEngine
from genai_lab.schemas import AudioJob


class HiggsAudioEngine(AudioEngine):
    """Adapter placeholder for Boson AI Higgs Audio generation."""

    name = "higgs"

    def synthesize(self, job: AudioJob) -> Path:
        try:
            import torch  # type: ignore
            import torchaudio  # type: ignore
            from boson_multimodal.data_types import ChatMLSample, Message  # type: ignore
            from boson_multimodal.serve.serve_engine import HiggsAudioServeEngine  # type: ignore
        except ImportError as exc:
            raise RuntimeError(
                "Higgs Audio is not installed yet. Clone/install boson-ai/higgs-audio, "
                "then rerun this command, or use `--engine mock` for pipeline tests."
            ) from exc

        model_path = "bosonai/higgs-audio-v2-generation-3B-base"
        tokenizer_path = "bosonai/higgs-audio-v2-tokenizer"
        device = "cuda" if torch.cuda.is_available() else "cpu"
        output_path = job.output_path
        output_path.parent.mkdir(parents=True, exist_ok=True)

        system_prompt = job.voice.style_prompt or (
            "Generate audio following instruction.\n\n"
            "<|scene_desc_start|>\nAudio is recorded from a quiet room.\n<|scene_desc_end|>"
        )
        messages = [
            Message(role="system", content=system_prompt),
            Message(role="user", content=job.text),
        ]

        engine = HiggsAudioServeEngine(model_path, tokenizer_path, device=device)
        response = engine.generate(
            chat_ml_sample=ChatMLSample(messages=messages),
            max_new_tokens=1024,
            temperature=0.3,
            top_p=0.95,
            top_k=50,
            stop_strings=["<|end_of_text|>", "<|eot_id|>"],
        )
        torchaudio.save(
            str(output_path),
            torch.from_numpy(response.audio)[None, :],
            response.sampling_rate,
        )
        return output_path
