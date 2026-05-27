#!/usr/bin/env bash
set -euo pipefail

PYTHON_BIN="${PYTHON_BIN:-.venv/bin/python}"
GENAI_BIN="${GENAI_BIN:-.venv/bin/genai}"

"${PYTHON_BIN}" -m pytest
"${PYTHON_BIN}" -m ruff check .
npm run video:typecheck

"${GENAI_BIN}" doctor
"${GENAI_BIN}" audio synthesize \
  --engine mock \
  --text "Hello! Today we are learning the word apple." \
  --out assets/generated/audio/apple.wav

"${GENAI_BIN}" manifest from-script \
  examples/scripts/english_lesson.yaml \
  --out assets/generated/manifests/english_lesson.json

npm --workspace apps/remotion run render -- \
  StoryVideo \
  ../../assets/generated/video/english_lesson.mp4 \
  --props ../../assets/generated/manifests/english_lesson.json

ffprobe -v error -show_entries format=duration \
  -of default=nw=1:nk=1 assets/generated/audio/apple.wav
ffprobe -v error -show_entries format=duration \
  -of default=nw=1:nk=1 assets/generated/video/english_lesson.mp4
