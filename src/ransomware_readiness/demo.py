"""Demo mode with synthetic assessment answers."""

from __future__ import annotations

import random

from ransomware_readiness.categories import ALL_CATEGORIES
from ransomware_readiness.categories.backup import Check


DEMO_SCORES = {
    "BKP-001": 3, "BKP-002": 2, "BKP-003": 3, "BKP-004": 1,
    "BKP-005": 3, "BKP-006": 0, "BKP-007": 2, "BKP-008": 1,
    "BKP-009": 2, "BKP-010": 2, "BKP-011": 3, "BKP-012": 2,
    "NET-001": 3, "NET-002": 1, "NET-003": 2, "NET-004": 2,
    "NET-005": 0, "NET-006": 3, "NET-007": 2, "NET-008": 1,
    "NET-009": 3, "NET-010": 2,
    "EPP-001": 3, "EPP-002": 3, "EPP-003": 1, "EPP-004": 0,
    "EPP-005": 2, "EPP-006": 1, "EPP-007": 3, "EPP-008": 2,
    "EPP-009": 2, "EPP-010": 3,
    "IAM-001": 3, "IAM-002": 3, "IAM-003": 2, "IAM-004": 1,
    "IAM-005": 3, "IAM-006": 2, "IAM-007": 0, "IAM-008": 2,
    "IAM-009": 1, "IAM-010": 2,
    "IR-001": 2, "IR-002": 1, "IR-003": 2, "IR-004": 2,
    "IR-005": 1, "IR-006": 2, "IR-007": 1, "IR-008": 0,
    "REC-001": 2, "REC-002": 3, "REC-003": 1, "REC-004": 0,
    "REC-005": 1, "REC-006": 2, "REC-007": 2, "REC-008": 1,
    "AWR-001": 3, "AWR-002": 2, "AWR-003": 3, "AWR-004": 1,
    "AWR-005": 2, "AWR-006": 3,
    "GOV-001": 3, "GOV-002": 0, "GOV-003": 2, "GOV-004": 2,
    "GOV-005": 1, "GOV-006": 2,
}


def get_demo_checks() -> dict[str, list[Check]]:
    result = {}
    for cat_cls in ALL_CATEGORIES:
        checks = cat_cls.get_checks()
        for check in checks:
            if check.id in DEMO_SCORES:
                check.score = DEMO_SCORES[check.id]
        result[cat_cls.slug] = checks
    return result


def generate_random_scores(seed: int | None = None) -> dict[str, int]:
    rng = random.Random(seed)
    scores = {}
    for cat_cls in ALL_CATEGORIES:
        for check in cat_cls.get_checks():
            weights = [0.15, 0.25, 0.30, 0.30]
            scores[check.id] = rng.choices([0, 1, 2, 3], weights=weights, k=1)[0]
    return scores
