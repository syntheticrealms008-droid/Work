#!/bin/bash
# Render History Shorts using cine engine

set -e

PROJECT_DIR="$1"
if [ -z "$PROJECT_DIR" ]; then
  echo "Usage: $0 <project-dir>"
  echo "Example: $0 history/eiffel_tower"
  exit 1
fi

echo "🎬 Rendering: $PROJECT_DIR"

cd /home/user/shorts-studio

# Run the cine render with output to MP4
timeout 1800 node cine/render.mjs "$PROJECT_DIR" --out video.mp4

echo "✅ Render complete: $PROJECT_DIR/video.mp4"
