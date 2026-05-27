from pathlib import Path

from genai_lab.workflows.manifest import load_script_yaml


def test_load_english_lesson_manifest() -> None:
    job = load_script_yaml(Path("examples/scripts/english_lesson.yaml"))

    assert job.title == "English Practice - Apple"
    assert job.composition == "StoryVideo"
    assert len(job.lines) == 3
    assert job.voices["default"].engine == "kokoro"

