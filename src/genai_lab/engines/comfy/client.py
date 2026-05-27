from pathlib import Path
from typing import Any
from uuid import uuid4

import httpx

from genai_lab.config import get_settings
from genai_lab.schemas import TalkingHeadJob


class ComfyUIClient:
    """Small ComfyUI HTTP client for workflow submission."""

    def __init__(self, base_url: str | None = None) -> None:
        self.base_url = (base_url or get_settings().comfyui_base_url).rstrip("/")
        self.client_id = str(uuid4())

    def health(self) -> bool:
        try:
            response = httpx.get(f"{self.base_url}/system_stats", timeout=3)
            return response.status_code == 200
        except httpx.HTTPError:
            return False

    def queue_prompt(self, workflow: dict[str, Any]) -> dict[str, Any]:
        response = httpx.post(
            f"{self.base_url}/prompt",
            json={"prompt": workflow, "client_id": self.client_id},
            timeout=30,
        )
        response.raise_for_status()
        return response.json()


def build_sadtalker_placeholder_workflow(job: TalkingHeadJob) -> dict[str, Any]:
    """Return a traceable placeholder until a local SadTalker ComfyUI graph is exported."""

    return {
        "_meta": {
            "kind": "sadtalker-placeholder",
            "source_image": str(Path(job.source_image)),
            "driving_audio": str(Path(job.driving_audio)),
            "output_path": str(Path(job.output_path)),
        }
    }

