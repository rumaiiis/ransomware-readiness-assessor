"""Tests for demo mode."""

from ransomware_readiness.demo import get_demo_checks, generate_random_scores, DEMO_SCORES
from ransomware_readiness.categories import ALL_CATEGORIES


def test_demo_checks_all_categories():
    checks = get_demo_checks()
    assert len(checks) == 8


def test_demo_checks_scores_applied():
    checks = get_demo_checks()
    for slug, check_list in checks.items():
        for check in check_list:
            if check.id in DEMO_SCORES:
                assert check.score == DEMO_SCORES[check.id]


def test_demo_scores_cover_all_checks():
    all_ids = set()
    for cat in ALL_CATEGORIES:
        for check in cat.get_checks():
            all_ids.add(check.id)
    assert all_ids == set(DEMO_SCORES.keys())


def test_random_scores_deterministic():
    s1 = generate_random_scores(seed=42)
    s2 = generate_random_scores(seed=42)
    assert s1 == s2


def test_random_scores_different_seeds():
    s1 = generate_random_scores(seed=1)
    s2 = generate_random_scores(seed=2)
    assert s1 != s2


def test_random_scores_valid_range():
    scores = generate_random_scores(seed=99)
    for check_id, score in scores.items():
        assert 0 <= score <= 3
