#!/usr/bin/env bash
set -euo pipefail

resolved_version=$(uv run .github/scripts/release.py \
  --version "$VERSION" --bump "$BUMP" --notes "$RUNNER_TEMP/notes.md")
echo "VERSION=$resolved_version" >> "$GITHUB_ENV"
