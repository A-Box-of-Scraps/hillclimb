# Hillclimb

Hillclimb is a methodology for humans and AI agents to work together on projects where results can be checked quickly
and reliably.

We use Hillclimb to build Hillclimb. Project knowledge and work records live in `.hillclimb/`. Use the
[use-hillclimb](skills/use-hillclimb/SKILL.md) skill when working on this project.

## Project Structure

Here is an overview of the project:

```text
.githooks/
.hillclimb/
  board/
  research/
  scripts/
  templates/
  metadata.yaml
  pyrightconfig.json
hillclimb/
  scripts/
  templates/
tests/
.gitattributes
.gitignore
AGENTS.md
CHANGELOG.md
dprint.json
LICENSE
mise.toml
pyrightconfig.json
README.md
ruff.toml
```

## Commits & Pull Requests

- Follow the Conventional Commits specification for commit messages.
- Pull request summaries should include the related issue(s), a brief description of the changes, and how the changes
  were tested.
