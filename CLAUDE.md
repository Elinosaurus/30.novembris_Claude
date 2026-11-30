# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Context

Learning project for an RTU LLP course (session of 30 November). The user is a beginner and communicates in Latvian — respond in Latvian, and explain code in simple, beginner-friendly terms (analogies, minimal jargon).

## Project layout

- Managed with `uv` (`uv_build` backend, Python >= 3.9, no dependencies yet).
- `src/_30_novembris_claude/` — the installable package; `main()` in `__init__.py` is exposed as the console script `30-novembris-claude`.
- `sveiki.py` (repo root) — standalone script, not part of the package: asks for a name via `input()` and greets in Latvian (falls back to "draugs" on empty input).
- `kalkulators.py` (repo root) — standalone 4-operation calculator; `dalit()` raises `ValueError` on division by zero. Tests in `test_kalkulators.py` (pytest, dev dependency).
- `.env` is git-ignored; `.vscode/settings.json` sets `python.terminal.useEnvFile: true`, so VS Code terminals load it automatically.

## Commands

```bash
uv run 30-novembris-claude      # run the package entry point
python3 sveiki.py                # run the greeting script (interactive)
echo "Anna" | python3 sveiki.py  # run it non-interactively
uv add <package>                 # add a dependency
uv run pytest                    # run all tests
uv run pytest test_kalkulators.py::test_dalit  # run a single test
```

No linter or formatter is configured yet.
