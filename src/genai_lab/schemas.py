from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field


class VoiceSpec(BaseModel):
    id: str = "default"
    engine: Literal["kokoro", "higgs", "mock"] = "kokoro"
    language: str = "en-us"
    speaker: str | None = None
    reference_audio: Path | None = None
    style_prompt: str | None = None


class ScriptLine(BaseModel):
    id: str
    text: str
    voice: str = "default"
    visual: str | None = None
    duration_seconds: float | None = Field(default=None, gt=0)


class AudioJob(BaseModel):
    text: str
    output_path: Path
    voice: VoiceSpec = Field(default_factory=VoiceSpec)
    seed: int | None = None


class TalkingHeadJob(BaseModel):
    source_image: Path
    driving_audio: Path
    output_path: Path
    expression_scale: float = 1.0
    pose_style: int = 0


class VideoJob(BaseModel):
    composition: str = "StoryVideo"
    title: str
    lines: list[ScriptLine]
    voices: dict[str, VoiceSpec] = Field(default_factory=lambda: {"default": VoiceSpec()})
    output_path: Path = Path("assets/generated/video/output.mp4")
    width: int = 1920
    height: int = 1080
    fps: int = 30

    @property
    def duration_seconds(self) -> float:
        return sum(line.duration_seconds or 3.0 for line in self.lines)

