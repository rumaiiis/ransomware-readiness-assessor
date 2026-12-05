"""Main assessment engine -- loads checks, collects answers, computes scores."""

from __future__ import annotations

import sys
from datetime import datetime, timezone

import yaml

from ransomware_readiness.categories import ALL_CATEGORIES
from ransomware_readiness.categories.backup import Check
from ransomware_readiness.demo import get_demo_checks
from ransomware_readiness.scoring import (
    AssessmentScore,
    CategoryScore,
    calculate_assessment,
    calculate_category_score,
    SCORE_LABELS,
)


class Assessor:
    def __init__(self, organization: str = ""):
        self.organization = organization
        self.assessment_date = datetime.now(timezone.utc).strftime("%B %Y")
        self.category_checks: dict[str, list[Check]] = {}

    def load_from_yaml(self, path: str) -> None:
        with open(path, "r") as f:
            data = yaml.safe_load(f)

        answers = data.get("answers", {})
        for cat_cls in ALL_CATEGORIES:
            checks = cat_cls.get_checks()
            cat_answers = answers.get(cat_cls.slug, {})
            for check in checks:
                if check.id in cat_answers:
                    score = cat_answers[check.id]
                    if isinstance(score, int) and 0 <= score <= 3:
                        check.score = score
            self.category_checks[cat_cls.slug] = checks

        if "organization" in data and not self.organization:
            self.organization = data["organization"]

    def load_demo(self) -> None:
        self.category_checks = get_demo_checks()

    def run_interactive(self) -> None:
        print(f"\n{'='*60}")
        print("  Ransomware Readiness Assessment")
        print(f"  Organization: {self.organization}")
        print(f"{'='*60}\n")
        print("Score each check on a 0-3 scale:")
        print("  0 = Not Implemented")
        print("  1 = Partially Implemented")
        print("  2 = Implemented (Not Tested)")
        print("  3 = Implemented & Validated")
        print()

        for cat_cls in ALL_CATEGORIES:
            checks = cat_cls.get_checks()
            print(f"\n--- {cat_cls.name} ({len(checks)} checks) ---\n")
            for check in checks:
                while True:
                    try:
                        raw = input(f"  [{check.id}] {check.title}\n"
                                    f"    {check.question}\n"
                                    f"    Score (0-3): ")
                        score = int(raw.strip())
                        if 0 <= score <= 3:
                            check.score = score
                            print(f"    -> {SCORE_LABELS[score]}\n")
                            break
                        print("    Please enter 0, 1, 2, or 3.")
                    except ValueError:
                        print("    Please enter a number (0-3).")
                    except (KeyboardInterrupt, EOFError):
                        print("\n\nAssessment cancelled.")
                        sys.exit(1)
            self.category_checks[cat_cls.slug] = checks

    def run_quick_check(self) -> None:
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

        print(f"\n{'='*60}")
        print("  Ransomware Readiness -- Quick Check")
        print(f"  Organization: {self.organization}")
        print(f"{'='*60}\n")
        print("Score each check on a 0-3 scale:")
        print("  0 = Not Implemented")
        print("  1 = Partially Implemented")
        print("  2 = Implemented (Not Tested)")
        print("  3 = Implemented & Validated")
        print()

        for cat_cls in ALL_CATEGORIES:
            checks = cat_cls.get_checks()
            critical_checks = [c for c in checks if c.id in critical_ids]
            if not critical_checks:
                self.category_checks[cat_cls.slug] = checks
                continue
            print(f"\n--- {cat_cls.name} ({len(critical_checks)} critical checks) ---\n")
            for check in critical_checks:
                while True:
                    try:
                        raw = input(f"  [{check.id}] {check.title}\n"
                                    f"    {check.question}\n"
                                    f"    Score (0-3): ")
                        score = int(raw.strip())
                        if 0 <= score <= 3:
                            check.score = score
                            print(f"    -> {SCORE_LABELS[score]}\n")
                            break
                        print("    Please enter 0, 1, 2, or 3.")
                    except ValueError:
                        print("    Please enter a number (0-3).")
                    except (KeyboardInterrupt, EOFError):
                        print("\n\nAssessment cancelled.")
                        sys.exit(1)
            self.category_checks[cat_cls.slug] = checks

    def calculate_scores(self) -> AssessmentScore:
        category_scores = []
        for cat_cls in ALL_CATEGORIES:
            checks = self.category_checks.get(cat_cls.slug, cat_cls.get_checks())
            cs = calculate_category_score(cat_cls, checks)
            category_scores.append(cs)
        return calculate_assessment(
            category_scores,
            organization=self.organization,
            assessment_date=self.assessment_date,
        )

    def export_answers_yaml(self) -> dict:
        result = {"organization": self.organization, "answers": {}}
        for cat_cls in ALL_CATEGORIES:
            checks = self.category_checks.get(cat_cls.slug, [])
            cat_answers = {}
            for check in checks:
                cat_answers[check.id] = check.score
            result["answers"][cat_cls.slug] = cat_answers
        return result
