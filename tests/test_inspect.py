from pathlib import Path

from zero_agentic.inspect import inventory


def test_inventory_returns_relative_paths_and_skips_generated_dirs(tmp_path: Path):
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "main.py").write_text("print('hello')", encoding="utf-8")
    (tmp_path / ".git").mkdir()
    (tmp_path / ".git" / "config").write_text("ignored", encoding="utf-8")
    (tmp_path / "node_modules").mkdir()
    (tmp_path / "node_modules" / "bundle.js").write_text("ignored", encoding="utf-8")

    assert inventory(tmp_path) == ["src/main.py"]


def test_inventory_respects_file_and_depth_limits(tmp_path: Path):
    (tmp_path / "root.txt").write_text("root", encoding="utf-8")
    (tmp_path / "nested").mkdir()
    (tmp_path / "nested" / "child.txt").write_text("child", encoding="utf-8")

    assert inventory(tmp_path, max_files=1) == ["root.txt"]
    assert inventory(tmp_path, max_depth=0) == ["root.txt"]


def test_inventory_rejects_invalid_limits(tmp_path: Path):
    import pytest

    with pytest.raises(ValueError):
        inventory(tmp_path, max_files=0)
    with pytest.raises(ValueError):
        inventory(tmp_path, max_depth=-1)


def test_inventory_does_not_follow_directory_symlinks(tmp_path: Path):
    outside = tmp_path.parent / f"{tmp_path.name}-outside"
    outside.mkdir()
    (outside / "secret.txt").write_text("not in project", encoding="utf-8")
    (tmp_path / "external").symlink_to(outside, target_is_directory=True)

    assert inventory(tmp_path) == []
