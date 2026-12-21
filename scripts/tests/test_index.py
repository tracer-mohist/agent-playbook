"""INDEX generation checks."""

from __future__ import annotations

import shutil
from pathlib import Path

from playbook.index_gen import check_indexes, write_indexes


def test_gen_index_check_detects_stale_file(base_repo: Path, fixtures: Path) -> None:
    write_indexes(base_repo)
    shutil.copy(fixtures / "invalid" / "stale-index.md", base_repo / "INDEX.md")
    problems = check_indexes(base_repo)
    assert any(rule == "INDEX-SYNC" for _, rule in problems)
