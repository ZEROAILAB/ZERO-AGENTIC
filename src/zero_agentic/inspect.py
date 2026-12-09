"""Bounded project inventory. It never executes project files."""
from __future__ import annotations

import os
from pathlib import Path

from zero_agentic.policy import confined_path

SKIP_DIRS = {
    ".git", ".venv", "venv", "__pycache__", "node_modules",
    ".pytest_cache", ".mypy_cache", ".ruff_cache", "dist", "build",
}


def inventory(root: Path, *, max_files: int = 500, max_depth: int = 5) -> list[str]:
    if max_files <= 0 or max_depth < 0:
        raise ValueError("max_files must be positive and max_depth non-negative")
    root = root.resolve(strict=True)
    results: list[str] = []
    for current, dirs, files in os.walk(root, followlinks=False):
        current_path = Path(current)
        depth = len(current_path.relative_to(root).parts)
        dirs[:] = sorted(
            name for name in dirs
            if name not in SKIP_DIRS and not (current_path / name).is_symlink()
        )
        if depth >= max_depth:
            dirs[:] = []
        for filename in sorted(files):
            candidate = current_path / filename
            try:
                resolved = confined_path(root, candidate.relative_to(root))
            except (PermissionError, OSError):
                continue
            if resolved.is_file():
                results.append(resolved.relative_to(root).as_posix())
                if len(results) >= max_files:
                    return results
    return results
