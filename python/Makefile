# day defaults to today during December 2026 (capped at 12); otherwise pass day=NN
ifndef day
ifeq ($(shell date +%Y-%m),2026-12)
day := $(shell d=$$(date +%d); if [ $$d -gt 12 ]; then echo 12; else echo $$d; fi)
endif
endif
maxlogs := 20

lint:
	uv run ruff check
	uv run ty check

format:
	uv run ruff format
	uv run ruff check --fix

test:
	uv run pytest

check: format lint test

require-day:
	@if [ -z "$(day)" ]; then echo "Pass day=NN (it only defaults to today in December 2026)"; exit 1; fi

run: require-day
	uv run python -m solutions.day_$(day)

sample: require-day
	uv run python -m solutions.day_$(day) --sample

profile: require-day
	uv run python -m cProfile -s tottime solutions/day_$(day).py | head -n $(maxlogs)
