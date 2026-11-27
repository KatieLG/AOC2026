# day defaults to today during December 2026 (capped at 12); otherwise pass day=NN
ifndef day
ifeq ($(shell date +%Y-%m),2026-12)
day := $(shell d=$$(date +%d); if [ $$d -gt 12 ]; then echo 12; else echo $$d; fi)
endif
endif

format:
	uiua fmt

test:
	uiua run tests/test_solutions.ua

check: format test

require-day:
	@if [ -z "$(day)" ]; then echo "Pass day=NN (it only defaults to today in December 2026)"; exit 1; fi

run: require-day
	uiua run solutions/day_$(day).ua

animate: require-day
	uiua run animations/day_$(day)_animated.ua

setup: require-day
	@if [ -f solutions/day_$(day).ua ]; then \
		echo "solutions/day_$(day).ua already exists"; \
	else \
		printf '%s\n' \
			'~ "../helpers/input.ua" ~ ReadSample' \
			'' \
			'Data ← (' \
			'  ReadSample "day_$(day)"' \
			')' \
			'' \
			'Data' \
			> solutions/day_$(day).ua; \
	fi
