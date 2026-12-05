"""Tests for framework mapping."""

import pytest

from ransomware_readiness.categories.backup import BackupCategory, Check
from ransomware_readiness.frameworks import (
    get_nist_function,
    get_nist_category_name,
    get_cis_control_name,
    map_nist_coverage,
    map_cis_coverage,
    NIST_CSF_FUNCTIONS,
    CIS_CONTROLS,
)
from ransomware_readiness.scoring import CategoryScore


def test_nist_function_identify():
    assert get_nist_function("ID.AM-5") == "Identify"


def test_nist_function_protect():
    assert get_nist_function("PR.AC-7") == "Protect"


def test_nist_function_detect():
    assert get_nist_function("DE.CM-1") == "Detect"


def test_nist_function_respond():
    assert get_nist_function("RS.RP-1") == "Respond"


def test_nist_function_recover():
    assert get_nist_function("RC.RP-1") == "Recover"


def test_nist_function_unknown():
    assert get_nist_function("XX.YY-1") == "Unknown"


def test_cis_control_name():
    assert get_cis_control_name(11) == "Data Recovery"


def test_cis_control_unknown():
    assert "CIS Control" in get_cis_control_name(99)


def test_nist_coverage_mapping():
    c1 = Check(id="X1", title="T", description="D", question="Q",
               remediation="R", nist_csf="PR.AC-7", cis_control=6)
    c1.score = 3
    c2 = Check(id="X2", title="T", description="D", question="Q",
               remediation="R", nist_csf="PR.IP-4", cis_control=11)
    c2.score = 0
    css = [CategoryScore(name="Test", slug="test", weight=1.0,
                         checks=[c1, c2], max_score=6, raw_score=3)]
    cov = map_nist_coverage(css)
    assert "Protect" in cov
    assert cov["Protect"].total_checks == 2
    assert cov["Protect"].implemented_checks == 1


def test_cis_coverage_mapping():
    c1 = Check(id="X1", title="T", description="D", question="Q",
               remediation="R", nist_csf="PR.AC-7", cis_control=6)
    c1.score = 2
    c2 = Check(id="X2", title="T", description="D", question="Q",
               remediation="R", nist_csf="PR.IP-4", cis_control=11)
    c2.score = 1
    css = [CategoryScore(name="Test", slug="test", weight=1.0,
                         checks=[c1, c2], max_score=6, raw_score=3)]
    cov = map_cis_coverage(css)
    assert 6 in cov
    assert 11 in cov
    assert cov[6].implemented_checks == 1
    assert cov[11].implemented_checks == 0


def test_all_cis_controls_defined():
    for i in range(1, 19):
        assert i in CIS_CONTROLS


def test_all_nist_functions_defined():
    assert len(NIST_CSF_FUNCTIONS) == 5
