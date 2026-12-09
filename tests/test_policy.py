from pathlib import Path

import pytest

from zero_agentic.policy import CapabilityPolicy, confined_path, resolve_project_root


def test_policy_defaults_to_deny_mutations_and_execution():
    policy = CapabilityPolicy()
    assert policy.allow_read and policy.allow_list
    assert not policy.allow_shell
    assert not policy.allow_write
    assert not policy.allow_delete
    assert not policy.allow_network


def test_resolve_project_root(tmp_path: Path):
    assert resolve_project_root(tmp_path) == tmp_path.resolve()


def test_reject_file_as_project_root(tmp_path: Path):
    file_path = tmp_path / "file.txt"
    file_path.write_text("x", encoding="utf-8")
    with pytest.raises(NotADirectoryError):
        resolve_project_root(file_path)


def test_reject_path_traversal(tmp_path: Path):
    with pytest.raises(PermissionError):
        confined_path(tmp_path, "../outside.txt")


def test_allow_child_path(tmp_path: Path):
    assert confined_path(tmp_path, "child.txt") == (tmp_path / "child.txt").resolve()
