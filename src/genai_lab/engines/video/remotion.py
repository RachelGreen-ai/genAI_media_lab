import json
import subprocess
from pathlib import Path

from genai_lab.schemas import VideoJob


class RemotionRenderer:
    """Thin wrapper around the Remotion CLI."""

    def render(self, job: VideoJob, props_path: Path) -> Path:
        job.output_path.parent.mkdir(parents=True, exist_ok=True)
        command = [
            "npm",
            "--workspace",
            "apps/remotion",
            "run",
            "render",
            "--",
            job.composition,
            str(job.output_path),
            "--props",
            str(props_path),
        ]
        subprocess.run(command, check=True)
        return job.output_path


def write_remotion_props(job: VideoJob, output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "title": job.title,
        "lines": [line.model_dump() for line in job.lines],
        "width": job.width,
        "height": job.height,
        "fps": job.fps,
    }
    output_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return output_path

