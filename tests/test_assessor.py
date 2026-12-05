"""Tests for the main assessor engine."""

import os
import tempfile

import yaml
import pytest

from ransomware_readiness.assessor import Assessor


def test_assessor_init():
    a = Assessor(organization="Test Org")
    assert a.organization == "Test Org"


def test_assessor_load_demo():
    a = Assessor()
    a.load_demo()
    assert len(a.category_checks) == 8


def test_assessor_calculate_scores_demo():
    a = Assessor(organization="Demo")
    a.load_demo()
    score = a.calculate_scores()
    assert score.total_checks == 70
    assert 0 < score.overall_percentage < 100


def test_assessor_load_yaml():
    answers = {
        "organization": "YAML Org",
        "answers": {
            "backup": {"BKP-001": 3, "BKP-002": 2},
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
        assert a.organization == "YAML Org"
        backup_checks = a.category_checks["backup"]
        scored = {c.id: c.score for c in backup_checks}
        assert scored["BKP-001"] == 3
        assert scored["BKP-002"] == 2
    finally:
        os.unlink(path)


def test_assessor_export_yaml():
    a = Assessor(organization="Export Test")
    a.load_demo()
    data = a.export_answers_yaml()
    assert data["organization"] == "Export Test"
    assert "backup" in data["answers"]
    assert "BKP-001" in data["answers"]["backup"]


def test_assessor_score_maturity():
    a = Assessor(organization="Maturity Test")
    a.load_demo()
    score = a.calculate_scores()
    assert score.maturity_level in ["Critical", "Low", "Moderate", "Good", "Strong"]
