#!/usr/bin/env bash
set -euo pipefail

uv version --project hillclimb --no-sync "$VERSION"

git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
git commit -m "chore(release): v$VERSION" -- CHANGELOG.md hillclimb/pyproject.toml hillclimb/uv.lock
git tag -a "v$VERSION" -m "Hillclimb v$VERSION"

for ext in zip tar.gz; do
  git archive --prefix="hillclimb-$VERSION/" -o "hillclimb-$VERSION.$ext" \
    "v$VERSION" -- hillclimb docs skills LICENSE CHANGELOG.md
done
