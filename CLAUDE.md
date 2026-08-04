# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A minimal, containerized sandbox for experimenting with [DuckDB](https://duckdb.org/) from Python. The Docker image is `python:3.12-slim` with the `duckdb` pip package installed. The repo root is bind-mounted into the container at `/workspace`, so files you edit on the host appear live inside the container.

## Commands

```bash
# Build the image
docker compose build

# Open an interactive Python REPL inside the container (duckdb preinstalled)
docker compose run --rm duckdb

# Run a one-off script (files are mounted at /workspace)
docker compose run --rm duckdb python your_script.py

# Open a shell instead of Python
docker compose run --rm duckdb bash

# Regenerate the sample dataset (run on host or in container)
python test-data/generate_sample.py
```

## Layout & conventions

- `data/` — persistent DuckDB database files live here. `*.duckdb`, `*.duckdb.wal`, and `*.tmp` are gitignored; only `.gitkeep` is tracked. Point `duckdb.connect("data/<name>.duckdb")` here so state survives across container runs (the whole repo is mounted, so this path works identically on host and in-container).
- `test-data/sample.csv` — committed 100k-row × 50-column fixture for load/query experiments.
- `test-data/generate_sample.py` — regenerates `sample.csv`. Uses a fixed seed (`random.seed(42)`), so output is deterministic. Columns cycle through 5 types by index (`col_idx % 5`): int, float, category (alpha/beta/gamma/delta/epsilon), ISO date, bool — so loading the CSV exercises a spread of DuckDB column types.

## Notes

- The container's default `CMD` is `python` (a bare REPL); `docker compose` sets `stdin_open`/`tty` so interactive sessions work.
- No test suite, linter, or build step beyond the Docker image — this is an exploration sandbox, not an application.
