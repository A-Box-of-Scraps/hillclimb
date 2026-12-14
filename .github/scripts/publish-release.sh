#!/usr/bin/env bash
set -euo pipefail

git push --atomic origin HEAD:refs/heads/main "refs/tags/v$VERSION"

flags=()
if [[ "${VERSION%%+*}" == *-* ]]; then
  flags+=(--prerelease)
fi

gh release create "v$VERSION" --verify-tag --title "Hillclimb v$VERSION" \
  --notes-file "$RUNNER_TEMP/notes.md" "${flags[@]}" \
  "hillclimb-$VERSION.zip" "hillclimb-$VERSION.tar.gz"
