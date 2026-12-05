"""Tests for HTML report generator."""

import os
import tempfile

from ransomware_readiness.assessor import Assessor
from ransomware_readiness.reporter import _bar_chart_svg, _gauge_svg, _radar_svg, generate_report
from ransomware_readiness.scoring import CategoryScore


def test_gauge_svg_contains_percentage():
    svg = _gauge_svg(75.0)
    assert "75%" in svg
    assert "<svg" in svg


def test_gauge_svg_colors():
    assert "#22c55e" in _gauge_svg(90)
    assert "#3b82f6" in _gauge_svg(75)
    assert "#f59e0b" in _gauge_svg(60)
    assert "#f97316" in _gauge_svg(40)
    assert "#ef4444" in _gauge_svg(10)


def test_radar_svg_has_svg_tag():
    css = [
        CategoryScore(name="A", slug="a", weight=0.5, checks=[], max_score=100, raw_score=70),
        CategoryScore(name="B", slug="b", weight=0.5, checks=[], max_score=100, raw_score=50),
        CategoryScore(name="C", slug="c", weight=0.5, checks=[], max_score=100, raw_score=30),
    ]
    svg = _radar_svg(css)
    assert "<svg" in svg
    assert "polygon" in svg


def test_radar_svg_empty():
    assert _radar_svg([]) == ""


def test_bar_chart_svg():
    css = [
        CategoryScore(name="TestCat", slug="tc", weight=0.5, checks=[], max_score=100, raw_score=65),
    ]
    svg = _bar_chart_svg(css)
    assert "<svg" in svg
    assert "65%" in svg


def test_generate_report_creates_file():
    a = Assessor(organization="Report Test")
    a.load_demo()
    score = a.calculate_scores()

    with tempfile.NamedTemporaryFile(suffix=".html", delete=False) as f:
        path = f.name

    try:
        result = generate_report(score, path)
        assert result == path
        assert os.path.exists(path)
        with open(path, "r") as f:
            content = f.read()
        assert "Report Test" in content
        assert "<!DOCTYPE html>" in content
        assert "NIST CSF" in content or "CIS" in content
    finally:
        os.unlink(path)


def test_report_contains_all_sections():
    a = Assessor(organization="Sections Test")
    a.load_demo()
    score = a.calculate_scores()

    with tempfile.NamedTemporaryFile(suffix=".html", delete=False) as f:
        path = f.name

    try:
        generate_report(score, path)
        with open(path, "r") as f:
            content = f.read()
        assert "Executive Summary" in content
        assert "Category Breakdown" in content
        assert "CIS Controls Coverage" in content
        assert "Detailed Assessment" in content
    finally:
        os.unlink(path)


def test_report_contains_check_ids():
    a = Assessor(organization="ID Test")
    a.load_demo()
    score = a.calculate_scores()

    with tempfile.NamedTemporaryFile(suffix=".html", delete=False) as f:
        path = f.name

    try:
        generate_report(score, path)
        with open(path, "r") as f:
            content = f.read()
        assert "BKP-001" in content
        assert "NET-001" in content
        assert "IAM-001" in content
    finally:
        os.unlink(path)
