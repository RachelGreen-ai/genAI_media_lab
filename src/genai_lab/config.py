from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings loaded from environment variables and .env."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    comfyui_base_url: str = "http://127.0.0.1:8188"
    default_tts_engine: str = Field("kokoro", validation_alias="GENAI_DEFAULT_TTS_ENGINE")
    default_video_engine: str = Field("remotion", validation_alias="GENAI_DEFAULT_VIDEO_ENGINE")
    input_dir: Path = Field(Path("assets/input"), validation_alias="GENAI_INPUT_DIR")
    output_dir: Path = Field(Path("assets/generated"), validation_alias="GENAI_OUTPUT_DIR")
    higgs_audio_repo: Path = Field(
        Path("external/higgs-audio"), validation_alias="HIGGS_AUDIO_REPO"
    )
    kokoro_model_dir: Path = Field(Path("models/kokoro"), validation_alias="KOKORO_MODEL_DIR")

    @property
    def audio_output_dir(self) -> Path:
        return self.output_dir / "audio"

    @property
    def video_output_dir(self) -> Path:
        return self.output_dir / "video"

    @property
    def manifest_output_dir(self) -> Path:
        return self.output_dir / "manifests"


@lru_cache
def get_settings() -> Settings:
    return Settings()
