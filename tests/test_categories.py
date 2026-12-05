"""Tests for assessment categories."""

import pytest

from ransomware_readiness.categories import ALL_CATEGORIES
from ransomware_readiness.categories.backup import BackupCategory, Check
from ransomware_readiness.categories.network import NetworkCategory
from ransomware_readiness.categories.endpoint import EndpointCategory
from ransomware_readiness.categories.identity import IdentityCategory
from ransomware_readiness.categories.incident_response import IncidentResponseCategory
from ransomware_readiness.categories.recovery import RecoveryCategory
from ransomware_readiness.categories.awareness import AwarenessCategory
from ransomware_readiness.categories.governance import GovernanceCategory


def test_all_categories_count():
    assert len(ALL_CATEGORIES) == 8


def test_total_checks_count():
    total = sum(len(cat.get_checks()) for cat in ALL_CATEGORIES)
    assert total == 70


def test_backup_has_12_checks():
    assert len(BackupCategory.get_checks()) == 12


def test_network_has_10_checks():
    assert len(NetworkCategory.get_checks()) == 10


def test_endpoint_has_10_checks():
    assert len(EndpointCategory.get_checks()) == 10


def test_identity_has_10_checks():
    assert len(IdentityCategory.get_checks()) == 10


def test_incident_response_has_8_checks():
    assert len(IncidentResponseCategory.get_checks()) == 8


def test_recovery_has_8_checks():
    assert len(RecoveryCategory.get_checks()) == 8


def test_awareness_has_6_checks():
    assert len(AwarenessCategory.get_checks()) == 6


def test_governance_has_6_checks():
    assert len(GovernanceCategory.get_checks()) == 6


def test_check_ids_unique():
    all_ids = []
    for cat in ALL_CATEGORIES:
        for check in cat.get_checks():
            all_ids.append(check.id)
    assert len(all_ids) == len(set(all_ids))


def test_check_has_required_fields():
    for cat in ALL_CATEGORIES:
        for check in cat.get_checks():
            assert check.id
            assert check.title
            assert check.description
            assert check.question
            assert check.remediation
            assert check.nist_csf
            assert check.cis_control > 0


def test_weights_sum_to_one():
    total = sum(cat.weight for cat in ALL_CATEGORIES)
    assert abs(total - 1.0) < 0.001


def test_check_default_score_is_zero():
    checks = BackupCategory.get_checks()
    for check in checks:
        assert check.score == 0


def test_check_score_mutable():
    checks = BackupCategory.get_checks()
    checks[0].score = 3
    assert checks[0].score == 3


def test_category_slugs_unique():
    slugs = [cat.slug for cat in ALL_CATEGORIES]
    assert len(slugs) == len(set(slugs))


def test_category_names_not_empty():
    for cat in ALL_CATEGORIES:
        assert cat.name
        assert cat.slug
