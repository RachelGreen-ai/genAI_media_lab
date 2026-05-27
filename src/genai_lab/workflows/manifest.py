from pathlib import Path
from typing import Any

import yaml

from genai_lab.schemas import ScriptLine, VideoJob, VoiceSpec


def load_script_yaml(path: Path) -> VideoJob:
    data: dict[str, Any] = yaml.safe_load(path.read_text(encoding="utf-8"))
    voices = {
        voice_id: VoiceSpec(id=voice_id, **voice_data)
        for voice_id, voice_data in data.get("voices", {}).items()
    }
    lines = [ScriptLine(**line) for line in data["lines"]]
    return VideoJob(
        title=data["title"],
        lines=lines,
        voices=voices or {"default": VoiceSpec()},
        output_path=Path(data.get("output_path", "assets/generated/video/output.mp4")),
        composition=data.get("composition", "StoryVideo"),
    )

