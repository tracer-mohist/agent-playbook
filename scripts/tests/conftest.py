"""Shared pytest fixtures for handbook lint tests."""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parents[1]
FIXTURES = Path(__file__).resolve().parent / "fixtures"
sys.path.insert(0, str(SCRIPTS))


@pytest.fixture
def fixtures() -> Path:
    return FIXTURES


@pytest.fixture
def base_repo(tmp_path: Path) -> Path:
    shutil.copytree(FIXTURES / "repo_base", tmp_path, dirs_exist_ok=True)
    (tmp_path / "scripts").mkdir(exist_ok=True)
    return tmp_path
