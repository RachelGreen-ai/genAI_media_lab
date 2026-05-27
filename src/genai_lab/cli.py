from pathlib import Path
from typing import Annotated

import typer
from rich.console import Console
from rich.table import Table

from genai_lab.config import get_settings
from genai_lab.engines.audio.registry import get_audio_engine
from genai_lab.engines.comfy.client import ComfyUIClient, build_sadtalker_placeholder_workflow
from genai_lab.engines.video.remotion import write_remotion_props
from genai_lab.schemas import AudioJob, TalkingHeadJob, VoiceSpec
from genai_lab.workflows.manifest import load_script_yaml

app = typer.Typer(help="GenAI Media Lab orchestration CLI.")
audio_app = typer.Typer(help="Audio and TTS commands.")
manifest_app = typer.Typer(help="Manifest generation commands.")
comfy_app = typer.Typer(help="ComfyUI workflow commands.")
app.add_typer(audio_app, name="audio")
app.add_typer(manifest_app, name="manifest")
app.add_typer(comfy_app, name="comfy")

console = Console()


@app.command()
def doctor() -> None:
    """Check local tool availability and configured paths."""

    settings = get_settings()
    table = Table(title="GenAI Media Lab Doctor")
    table.add_column("Check")
    table.add_column("Value")
    table.add_column("Status")

    for directory in [
        settings.input_dir,
        settings.audio_output_dir,
        settings.video_output_dir,
        settings.manifest_output_dir,
    ]:
        directory.mkdir(parents=True, exist_ok=True)
        table.add_row(str(directory), "directory", "ok")

    comfy = ComfyUIClient(settings.comfyui_base_url)
    table.add_row("ComfyUI", settings.comfyui_base_url, "ok" if comfy.health() else "not running")
    table.add_row("Default TTS", settings.default_tts_engine, "configured")
    table.add_row("Default video", settings.default_video_engine, "configured")
    console.print(table)


@audio_app.command("synthesize")
def synthesize_audio(
    text: Annotated[str, typer.Option(help="Text to synthesize.")],
    out: Annotated[
        Path, typer.Option(help="Output WAV path.")
    ] = Path("assets/generated/audio/output.wav"),
    engine: Annotated[str, typer.Option(help="Audio engine: mock, kokoro, or higgs.")] = "mock",
    voice: Annotated[
        str, typer.Option(help="Voice/speaker id for the selected engine.")
    ] = "default",
    language: Annotated[str, typer.Option(help="Language tag.")] = "en-us",
) -> None:
    """Synthesize one audio file."""

    audio_engine = get_audio_engine(engine)
    voice_spec = VoiceSpec(id=voice, engine=engine, language=language, speaker=voice)
    output_path = audio_engine.synthesize(AudioJob(text=text, output_path=out, voice=voice_spec))
    console.print(f"[green]Wrote audio:[/green] {output_path}")


@manifest_app.command("from-script")
def manifest_from_script(
    script: Annotated[Path, typer.Argument(help="YAML script path.")],
    out: Annotated[Path, typer.Option(help="Output JSON props path.")] = Path(
        "assets/generated/manifests/remotion-props.json"
    ),
) -> None:
    """Convert a YAML script into Remotion props."""

    job = load_script_yaml(script)
    output_path = write_remotion_props(job, out)
    console.print(f"[green]Wrote manifest:[/green] {output_path}")


@comfy_app.command("sadtalker-plan")
def sadtalker_plan(
    image: Annotated[Path, typer.Option(help="Source portrait/image path.")],
    audio: Annotated[Path, typer.Option(help="Driving audio path.")],
    out: Annotated[Path, typer.Option(help="Output video path.")] = Path(
        "assets/generated/video/talking-head.mp4"
    ),
) -> None:
    """Create a placeholder SadTalker workflow payload for later ComfyUI export wiring."""

    workflow = build_sadtalker_placeholder_workflow(
        TalkingHeadJob(source_image=image, driving_audio=audio, output_path=out)
    )
    console.print_json(data=workflow)
