from pathlib import Path

import pytest

from markdowndata import cli


def test_skilldir_prints_absolute_skills_path(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["markdowndata", "skilldir"])

    cli.main()

    expected_path = Path(cli.__file__).resolve().parent / "skills"
    captured = capsys.readouterr()
    assert captured.out == f"{expected_path}\n"
    assert captured.err == ""
    assert expected_path.is_absolute()
    assert expected_path.is_dir()


def test_help_lists_skilldir(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["markdowndata", "--help"])

    with pytest.raises(SystemExit) as exc_info:
        cli.main()

    assert exc_info.value.code == 0
    assert "skilldir" in capsys.readouterr().out


def test_unknown_command_is_rejected(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["markdowndata", "unknown"])

    with pytest.raises(SystemExit) as exc_info:
        cli.main()

    captured = capsys.readouterr()
    assert exc_info.value.code == 2
    assert "invalid choice" in captured.err
    assert captured.out == ""
