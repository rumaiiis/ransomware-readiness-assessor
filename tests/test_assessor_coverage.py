"""Additional assessor tests for coverage -- interactive methods and edge cases."""

import os
import tempfile
from unittest.mock import patch

import yaml

from ransomware_readiness.assessor import Assessor
from ransomware_readiness.categories import ALL_CATEGORIES


def test_interactive_assessment():
    a = Assessor(organization="Interactive Test")
    total_checks = sum(len(c.get_checks()) for c in ALL_CATEGORIES)
    inputs = ["2\n"] * total_checks

    with patch("builtins.input", side_effect=[s.strip() for s in inputs]):
        a.run_interactive()

    assert len(a.category_checks) == 8
    for slug, checks in a.category_checks.items():
        for check in checks:
            assert check.score == 2


def test_interactive_invalid_then_valid():
    a = Assessor(organization="Retry Test")
    total_checks = sum(len(c.get_checks()) for c in ALL_CATEGORIES)
    inputs = ["5", "abc", "3"] + ["1"] * (total_checks - 1)

    with patch("builtins.input", side_effect=[s for s in inputs]):
        a.run_interactive()

    first_cat = ALL_CATEGORIES[0]
    checks = a.category_checks[first_cat.slug]
    assert checks[0].score == 3


def test_interactive_keyboard_interrupt():
    a = Assessor(organization="Cancel Test")
    with patch("builtins.input", side_effect=KeyboardInterrupt):
        try:
            a.run_interactive()
            assert False, "Should have called sys.exit"
        except SystemExit as e:
            assert e.code == 1


def test_quick_check():
    a = Assessor(organization="Quick Test")
    critical_ids = {
        "BKP-002", "BKP-004", "BKP-006",
        "NET-003", "NET-005",
        "EPP-001", "EPP-002", "EPP-007",
        "IAM-001", "IAM-002", "IAM-003",
        "IR-001", "IR-002",
        "REC-001", "REC-004",
        "AWR-001",
        "GOV-001",
    }
    inputs = ["3"] * len(critical_ids)

    with patch("builtins.input", side_effect=inputs):
        a.run_quick_check()

    assert len(a.category_checks) == 8


def test_quick_check_invalid_then_valid():
    a = Assessor(organization="Quick Retry")
    critical_ids = {
        "BKP-002", "BKP-004", "BKP-006",
        "NET-003", "NET-005",
        "EPP-001", "EPP-002", "EPP-007",
        "IAM-001", "IAM-002", "IAM-003",
        "IR-001", "IR-002",
        "REC-001", "REC-004",
        "AWR-001",
        "GOV-001",
    }
    inputs = ["bad", "2"] + ["1"] * (len(critical_ids) - 1)

    with patch("builtins.input", side_effect=inputs):
        a.run_quick_check()

    assert len(a.category_checks) == 8


def test_quick_check_eof():
    a = Assessor(organization="EOF Test")
    with patch("builtins.input", side_effect=EOFError):
        try:
            a.run_quick_check()
            assert False, "Should have called sys.exit"
        except SystemExit as e:
            assert e.code == 1


def test_load_yaml_with_organization_override():
    answers = {
        "organization": "YAML Org",
        "answers": {
            "backup": {},
            "network": {},
            "endpoint": {},
            "identity": {},
            "incident_response": {},
            "recovery": {},
            "awareness": {},
            "governance": {},
        },
    }
    with tempfile.NamedTemporaryFile(mode="w", suffix=".yml", delete=False) as f:
        yaml.dump(answers, f)
        path = f.name

    try:
        a = Assessor(organization="Override Org")
        a.load_from_yaml(path)
        assert a.organization == "Override Org"
    finally:
        os.unlink(path)


def test_load_yaml_invalid_scores():
    answers = {
        "answers": {
            "backup": {"BKP-001": 5, "BKP-002": -1, "BKP-003": "bad"},
            "network": {},
            "endpoint": {},
            "identity": {},
            "incident_response": {},
            "recovery": {},
            "awareness": {},
            "governance": {},
        },
    }
    with tempfile.NamedTemporaryFile(mode="w", suffix=".yml", delete=False) as f:
        yaml.dump(answers, f)
        path = f.name

    try:
        a = Assessor()
        a.load_from_yaml(path)
        backup_checks = a.category_checks["backup"]
        scored = {c.id: c.score for c in backup_checks}
        assert scored["BKP-001"] == 0
        assert scored["BKP-002"] == 0
    finally:
        os.unlink(path)


def test_calculate_scores_no_checks():
    a = Assessor(organization="Empty")
    score = a.calculate_scores()
    assert score.total_checks == 70
    assert score.overall_percentage == 0.0


def test_export_yaml_roundtrip():
    a = Assessor(organization="Roundtrip")
    a.load_demo()
    exported = a.export_answers_yaml()

    with tempfile.NamedTemporaryFile(mode="w", suffix=".yml", delete=False) as f:
        yaml.dump(exported, f)
        path = f.name

    try:
        b = Assessor()
        b.load_from_yaml(path)
        score_a = a.calculate_scores()
        score_b = b.calculate_scores()
        assert abs(score_a.overall_percentage - score_b.overall_percentage) < 0.01
    finally:
        os.unlink(path)
