"""Default-deny capability policy and project-root path confinement."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class CapabilityPolicy:
    allow_read: bool = True
    allow_list: bool = True
    allow_shell: bool = False
    allow_write: bool = False
    allow_delete: bool = False
    allow_network: bool = False

    def describe(self) -> dict[str, bool]:
        return {
            "read": self.allow_read,
            "list": self.allow_list,
            "shell": self.allow_shell,
            "write": self.allow_write,
            "delete": self.allow_delete,
            "network": self.allow_network,
        }


def resolve_project_root(value: str | Path) -> Path:
    root = Path(value).expanduser().resolve(strict=True)
    if not root.is_dir():
        raise NotADirectoryError(f"Project root is not a directory: {root}")
    return root


def confined_path(root: Path, relative: str | Path) -> Path:
    canonical_root = root.resolve(strict=True)
    candidate = (canonical_root / relative).resolve(strict=False)
    try:
        candidate.relative_to(canonical_root)
    except ValueError as exc:
        raise PermissionError(f"Path escapes project root: {relative}") from exc
    return candidate
