.DEFAULT_GOAL := help

.PHONY: help install-tools hooks pre-commit fmt fmt-check lint typecheck test gen-index verify-ci

help:  ## show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
		| awk 'BEGIN {FS = ":.*?## "}; {printf "  %-14s %s\n", $$1, $$2}'

install-tools:  ## install locked development dependencies
	uv sync --locked

hooks:  ## install git hooks
	uv run pre-commit install

pre-commit:  ## run pre-commit against all files
	uv run python scripts/cli.py pre-commit

fmt:  ## format Python automation
	uv run python scripts/cli.py fmt

fmt-check:  ## check Python formatting without writing
	uv run python scripts/cli.py fmt-check

lint:  ## run handbook lint and Ruff
	uv run python scripts/cli.py lint

typecheck:  ## run mypy in strict mode
	uv run python scripts/cli.py typecheck

test:  ## run pytest
	uv run python scripts/cli.py test

gen-index:  ## regenerate INDEX.md files
	uv run python scripts/cli.py gen-index

verify-ci:  ## run the same checks as GitHub Actions
	uv run python scripts/cli.py verify-ci
