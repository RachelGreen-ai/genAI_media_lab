# GenAI Media Lab

A local-first scaffold for generating audio and video across several engines:

- Text-to-speech and richer audio generation through Kokoro and Higgs Audio adapters.
- Talking-head generation through a ComfyUI SadTalker workflow adapter.
- Programmatic video generation and editing through Remotion.
- Reusable manifests so different projects can share the same pipeline: kids learning videos, side-project commercials, demos, social clips, narrated stories, and experiments.

## Current Status

This repo is intentionally scaffolded before heavy model installation. The code gives you a clean orchestration layer, typed job manifests, a CLI, example manifests, and a Remotion starter composition. Engine adapters are split out so real model integrations can be added without changing workflow shape.

## Architecture

```text
scripts / ideas / prompts
        |
        v
Python CLI + workflow manifests
        |
        +--> audio adapters: kokoro, higgs, mock
        +--> video adapters: remotion
        +--> avatar adapters: ComfyUI SadTalker
        |
        v
assets/generated/{audio,video,images,manifests}
```

## Quick Start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env

genai doctor
genai audio synthesize --text "Hello, let's learn the word apple." --out assets/generated/audio/apple.wav
genai manifest from-script examples/scripts/english_lesson.yaml --out assets/generated/manifests/english_lesson.json
```

For Remotion:

```bash
npm install
npm run video:studio
npm run video:render:sample
```

Run the local smoke test:

```bash
scripts/smoke_test.sh
```

## Important Safety Note

Because this repo is meant to support family videos and voice cloning experiments, keep private media under `assets/input/private/` or outside the repo. Generated outputs and local model folders are ignored by git by default. Get explicit permission before cloning voices or animating a real person's likeness.

## Source References

- Higgs Audio: https://github.com/boson-ai/higgs-audio
- Kokoro: https://github.com/hexgrad/kokoro
- SadTalker: https://github.com/OpenTalker/SadTalker
- ComfyUI Manager: https://github.com/Comfy-Org/ComfyUI-Manager
- Remotion docs: https://www.remotion.dev/docs/
