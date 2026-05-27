# Setup Notes

## Python Orchestration

Install the local package:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

Use `genai audio synthesize --engine mock ...` first. The mock engine produces a WAV file without downloading models, which is useful for testing the pipeline.

If this machine's pip config points at a private index, install with public PyPI explicitly:

```bash
.venv/bin/python -m pip install --index-url https://pypi.org/simple -e ".[dev,audio]"
```

## Kokoro

The Kokoro adapter expects the Python package to expose `KPipeline`. Add the runtime that matches your machine, then run:

```bash
genai audio synthesize --engine kokoro --voice af_heart --text "Hello!"
```

Linux may need `espeak-ng` installed for phonemization.

## Higgs Audio

Higgs Audio is GPU-oriented. The upstream project recommends CUDA/NVIDIA containers and notes that high-quality generation may require a GPU with substantial VRAM. Clone/install the upstream repo outside tracked source or under `external/`.

## ComfyUI SadTalker

Run ComfyUI locally, install SadTalker-related custom nodes, and export a working workflow JSON once you have the node graph. This repo currently includes a placeholder payload builder so workflow wiring has a home before the exact local node IDs are known.

## Remotion

Install Node dependencies and open Studio:

```bash
npm install
npm run video:studio
```

Generated manifests from `genai manifest from-script` can be passed into Remotion renders as props.
