# Advent of Code 2026

Python solutions for Advent of code 2026

## Setup

1. Setup the session token that AOCD uses:

```bash
echo "session_token" > ~/.config/aocd/token
```

2. Install dependencies:

```bash
uv sync
```

## Puzzle Data

This includes a CLI using the aocd package for automatically generating the solution file for the day and fetching the sample/puzzle data.

```bash
aoc                       # generates for today (December 2026 only, capped at day 12)
aoc --day 5 --year 2025   # Provide parameters to generate data for other days
```

Outside December 2026, `--day` (and `day=NN` for the make targets) is required.

This creates:

- `solutions/day_XX.py` - solution template with expected sample answers pre-filled
- `data/day_XX/data.txt` - Puzzle input
- `data/day_XX/sample.txt` - Sample input from the puzzle description

## Dev Commands

| Command                | Description                               |
| ---------------------- | ----------------------------------------- |
| `make run`             | Run today's solution                      |
| `make run day=01`      | Run solution for specified day            |
| `make sample day=01`   | Run solution with sample input            |
| `make profile day=01`  | Profile solution with cProfile            |
| `make format`          | Format code with ruff                     |
| `make lint`            | Lint with ruff and type check with ty     |
| `make test`            | Run unit tests                            |
| `make check`           | Run format, lint, and test                |
