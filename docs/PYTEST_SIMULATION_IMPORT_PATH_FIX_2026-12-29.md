# Pytest Simulation Import-Path Fix

**Date:** 2026-12-29  
**Affected repository:** AI-Mobile-Assistant-Robot  
**Status:** Patch prepared; local targeted validation passed; PR review pending.

## Failure reproduced from GitHub Actions

The main-branch HOMEGUARD CI and HOMEGUARD Security test jobs both failed during pytest collection:

```
tests/test_nomad_side_by_side_sim.py
ModuleNotFoundError: No module named 'simulation'
```

The workflow installs the `homeguard-ai` project from the `src` directory and invokes the `pytest` console entry point. The test imports the repository-root `simulation` package. The pytest configuration did not explicitly add the repository root to the import path.

## Change

Added the following setting under `[tool.pytest.ini_options]` in `pyproject.toml`:

```toml
pythonpath = ["."]
```

This makes the repository-root simulation package importable during pytest collection without relying on shell-specific `PYTHONPATH` settings.

## Local validation

A dependency-free local fixture reconstructed from the repository's checked-in simulator module and the exact 19-test side-by-side test module was run with pytest and the updated pytest configuration:

- Pytest collection/import: PASS
- Side-by-side simulator tests: **19 passed, 0 failed**
- Explicit environment `PYTHONPATH`: not required for the passing pytest-config test.

This is a targeted reproduction, not a full checkout of the repository. The complete repository suite, package build, dependency audit, and GitHub Actions rerun have not been executed in this environment.

## Safety boundary

The simulator is deterministic software-only policy logic. Passing tests do not validate robot firmware, sensing, motor control, physical collision avoidance, or real-world safety.

## Reproduction

```bash
python -m pip install -e ".[dev]"
pytest
```
