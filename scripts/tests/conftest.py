"""Shared pytest fixtures for handbook lint tests."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parents[1]
TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(TESTS))


@pytest.fixture
def base_repo(tmp_path: Path) -> Path:
    from repo_factory import make_base_repo

    return make_base_repo(tmp_path)
