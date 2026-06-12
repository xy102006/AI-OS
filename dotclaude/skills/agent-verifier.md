---
name: agent-verifier
description: Activate Python virtualenv with uv sync — use when setting up a Python project environment, installing deps, or preparing to run Python code
---

## agent-verifier

Use this skill when the user needs to set up or verify a Python project environment using uv.

## Steps

1. Run `uv sync` to install dependencies
2. Activate the virtualenv: `source .venv/bin/activate`
3. Report the active Python version and path

## Notes

- The virtualenv is expected at `.venv` in the project root
- If `.venv` doesn't exist, run `uv venv` first
- If `uv` is not installed, suggest: `pip install uv`
