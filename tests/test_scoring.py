"""Tests for scoring engine."""

import pytest

from ransomware_readiness.categories.backup import BackupCategory, Check
from ransomware_readiness.scoring import (
    CategoryScore,
    AssessmentScore,
    calculate_category_score,
    calculate_assessment,
    MATURITY_LEVELS,
    SCORE_LABELS,
)


def test_category_score_percentage_zero():
    checks = BackupCategory.get_checks()
    cs = calculate_category_score(BackupCategory, checks)
    assert cs.percentage == 0.0


def test_category_score_percentage_full():
    checks = BackupCategory.get_checks()
    for c in checks:
        c.score = 3
    cs = calculate_category_score(BackupCategory, checks)
    assert cs.percentage == 100.0


def test_category_score_percentage_half():
    checks = [Check(id="T1", title="T", description="D", question="Q",
                    remediation="R", nist_csf="PR.IP-4", cis_control=11)]
    checks[0].score = 1
    cs = CategoryScore(name="Test", slug="test", weight=0.5,
                       checks=checks, max_score=3, raw_score=1)
    assert abs(cs.percentage - 33.33) < 0.1


def test_category_maturity_critical():
    cs = CategoryScore(name="T", slug="t", weight=0.1, checks=[],
                       max_score=100, raw_score=10)
    assert cs.maturity == "Critical"


def test_category_maturity_low():
    cs = CategoryScore(name="T", slug="t", weight=0.1, checks=[],
                       max_score=100, raw_score=40)
    assert cs.maturity == "Low"


def test_category_maturity_moderate():
    cs = CategoryScore(name="T", slug="t", weight=0.1, checks=[],
                       max_score=100, raw_score=60)
    assert cs.maturity == "Moderate"


def test_category_maturity_good():
    cs = CategoryScore(name="T", slug="t", weight=0.1, checks=[],
                       max_score=100, raw_score=80)
    assert cs.maturity == "Good"


def test_category_maturity_strong():
    cs = CategoryScore(name="T", slug="t", weight=0.1, checks=[],
                       max_score=100, raw_score=95)
    assert cs.maturity == "Strong"


def test_assessment_overall_zero():
    css = [CategoryScore(name="T", slug="t", weight=1.0, checks=[],
                         max_score=100, raw_score=0)]
    score = calculate_assessment(css)
    assert score.overall_percentage == 0.0


def test_assessment_overall_full():
    css = [CategoryScore(name="T", slug="t", weight=1.0, checks=[],
                         max_score=100, raw_score=100)]
    score = calculate_assessment(css)
    assert score.overall_percentage == 100.0


def test_assessment_weighted_mix():
    css = [
        CategoryScore(name="A", slug="a", weight=0.75, checks=[],
                      max_score=100, raw_score=100),
        CategoryScore(name="B", slug="b", weight=0.25, checks=[],
                      max_score=100, raw_score=0),
    ]
    score = calculate_assessment(css)
    assert score.overall_percentage == 75.0


def test_assessment_total_checks():
    c1 = Check(id="X1", title="T", description="D", question="Q",
               remediation="R", nist_csf="PR.IP-4", cis_control=11)
    c2 = Check(id="X2", title="T", description="D", question="Q",
               remediation="R", nist_csf="PR.IP-4", cis_control=11)
    css = [CategoryScore(name="A", slug="a", weight=1.0, checks=[c1, c2],
                         max_score=6, raw_score=3)]
    score = calculate_assessment(css)
    assert score.total_checks == 2


def test_assessment_implemented_checks():
    c1 = Check(id="X1", title="T", description="D", question="Q",
               remediation="R", nist_csf="PR.IP-4", cis_control=11)
    c1.score = 2
    c2 = Check(id="X2", title="T", description="D", question="Q",
               remediation="R", nist_csf="PR.IP-4", cis_control=11)
    c2.score = 1
    css = [CategoryScore(name="A", slug="a", weight=1.0, checks=[c1, c2],
                         max_score=6, raw_score=3)]
    score = calculate_assessment(css)
    assert score.implemented_checks == 1


def test_assessment_critical_gaps():
    c1 = Check(id="X1", title="T", description="D", question="Q",
               remediation="R", nist_csf="PR.IP-4", cis_control=11,
               risk_weight=1.5)
    c1.score = 0
    c2 = Check(id="X2", title="T", description="D", question="Q",
               remediation="R", nist_csf="PR.IP-4", cis_control=11,
               risk_weight=0.5)
    c2.score = 0
    css = [CategoryScore(name="A", slug="a", weight=1.0, checks=[c1, c2],
                         max_score=6, raw_score=0)]
    score = calculate_assessment(css)
    assert len(score.critical_gaps) == 1
    assert score.critical_gaps[0].id == "X1"


def test_checks_by_score():
    c1 = Check(id="X1", title="T", description="D", question="Q",
               remediation="R", nist_csf="PR.IP-4", cis_control=11)
    c1.score = 0
    c2 = Check(id="X2", title="T", description="D", question="Q",
               remediation="R", nist_csf="PR.IP-4", cis_control=11)
    c2.score = 3
    c3 = Check(id="X3", title="T", description="D", question="Q",
               remediation="R", nist_csf="PR.IP-4", cis_control=11)
    c3.score = 3
    css = [CategoryScore(name="A", slug="a", weight=1.0, checks=[c1, c2, c3],
                         max_score=9, raw_score=6)]
    score = calculate_assessment(css)
    assert score.checks_by_score(3) == 2
    assert score.checks_by_score(0) == 1


def test_score_labels_complete():
    assert 0 in SCORE_LABELS
    assert 1 in SCORE_LABELS
    assert 2 in SCORE_LABELS
    assert 3 in SCORE_LABELS


def test_maturity_levels_ordered():
    thresholds = [t for t, _, _ in MATURITY_LEVELS]
    assert thresholds == sorted(thresholds)
