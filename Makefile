.PHONY: fmt fmt-check lint test gen-index check verify-ci install-tools

install-tools:
	python3 scripts/playbook.py install-tools

fmt:
	python3 scripts/playbook.py fmt

fmt-check:
	python3 scripts/playbook.py fmt-check

lint:
	python3 scripts/playbook.py lint

test:
	python3 scripts/playbook.py test

gen-index:
	python3 scripts/playbook.py gen-index

check:
	python3 scripts/playbook.py verify-ci

verify-ci:
	python3 scripts/playbook.py verify-ci
