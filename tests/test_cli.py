"""Tests for CLI interface."""

import os
import sys
import tempfile

import pytest

from ransomware_readiness.cli import main


def test_cli_demo(tmp_path, monkeypatch):
    output = str(tmp_path / "test_demo.html")
    monkeypatch.setattr(sys, "argv", ["ransomware-readiness", "demo", "-o", output])
    main()
    assert os.path.exists(output)


def test_cli_demo_with_org(tmp_path, monkeypatch):
    output = str(tmp_path / "test_demo_org.html")
    monkeypatch.setattr(sys, "argv", [
        "ransomware-readiness", "demo", "--org", "Test Corp", "-o", output
    ])
    main()
    assert os.path.exists(output)
    with open(output) as f:
        assert "Test Corp" in f.read()


def test_cli_assess_from_yaml(tmp_path, monkeypatch):
    import yaml
    answers = {
        "organization": "CLI Test Org",
        "answers": {
            "backup": {"BKP-001": 2},
            "network": {},
            "endpoint": {},
            "identity": {},
            "incident_response": {},
            "recovery": {},
            "awareness": {},
            "governance": {},
        },
    }
    input_path = str(tmp_path / "answers.yml")
    with open(input_path, "w") as f:
        yaml.dump(answers, f)

    output = str(tmp_path / "test_assess.html")
    monkeypatch.setattr(sys, "argv", [
        "ransomware-readiness", "assess",
        "--org", "CLI Test Org",
        "--input", input_path,
        "-o", output,
    ])
    main()
    assert os.path.exists(output)


def test_cli_export_template(tmp_path, monkeypatch):
    output = str(tmp_path / "template.yml")
    monkeypatch.setattr(sys, "argv", [
        "ransomware-readiness", "export-template", "-o", output
    ])
    main()
    assert os.path.exists(output)
    import yaml
    with open(output) as f:
        data = yaml.safe_load(f)
    assert "answers" in data


def test_cli_no_command(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["ransomware-readiness"])
    with pytest.raises(SystemExit) as exc_info:
        main()
    assert exc_info.value.code == 1


def test_cli_version(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["ransomware-readiness", "--version"])
    with pytest.raises(SystemExit) as exc_info:
        main()
    assert exc_info.value.code == 0
    captured = capsys.readouterr()
    assert "1.0.0" in captured.out
