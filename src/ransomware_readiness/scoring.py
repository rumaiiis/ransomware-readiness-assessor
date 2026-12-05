"""Risk scoring engine with weighted categories and maturity mapping."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ransomware_readiness.categories.backup import Check


MATURITY_LEVELS = [
    (0.25, "Critical", "Immediate action required -- severe gaps across multiple areas"),
    (0.50, "Low", "Significant gaps exist -- prioritize remediation of critical findings"),
    (0.70, "Moderate", "Key areas need improvement -- address high-risk gaps"),
    (0.85, "Good", "Minor gaps to address -- maintain momentum on improvements"),
    (1.01, "Strong", "Maintain and validate -- continue regular testing and assessment"),
]

SCORE_LABELS = {
    0: "Not Implemented",
    1: "Partially Implemented",
    2: "Implemented (Not Tested)",
    3: "Implemented & Validated",
}


@dataclass
class CategoryScore:
    name: str
    slug: str
    weight: float
    checks: list[Check]
    max_score: int = 0
    raw_score: int = 0

    @property
    def percentage(self) -> float:
        if self.max_score == 0:
            return 0.0
        return (self.raw_score / self.max_score) * 100

    @property
    def weighted_score(self) -> float:
        return (self.percentage / 100) * self.weight

    @property
    def maturity(self) -> str:
        pct = self.percentage / 100
        for threshold, level, _ in MATURITY_LEVELS:
            if pct < threshold:
                return level
        return "Strong"


@dataclass
class AssessmentScore:
    category_scores: list[CategoryScore]
    organization: str = ""
    assessment_date: str = ""

    @property
    def overall_percentage(self) -> float:
        total_weighted = sum(cs.weighted_score for cs in self.category_scores)
        total_weight = sum(cs.weight for cs in self.category_scores)
        if total_weight == 0:
            return 0.0
        return (total_weighted / total_weight) * 100

    @property
    def maturity_level(self) -> str:
        pct = self.overall_percentage / 100
        for threshold, level, _ in MATURITY_LEVELS:
            if pct < threshold:
                return level
        return "Strong"

    @property
    def maturity_description(self) -> str:
        pct = self.overall_percentage / 100
        for threshold, _, desc in MATURITY_LEVELS:
            if pct < threshold:
                return desc
        return MATURITY_LEVELS[-1][2]

    @property
    def total_checks(self) -> int:
        return sum(len(cs.checks) for cs in self.category_scores)

    @property
    def implemented_checks(self) -> int:
        count = 0
        for cs in self.category_scores:
            for check in cs.checks:
                if check.score >= 2:
                    count += 1
        return count

    @property
    def critical_gaps(self) -> list[Check]:
        gaps = []
        for cs in self.category_scores:
            for check in cs.checks:
                if check.score == 0 and check.risk_weight >= 1.2:
                    gaps.append(check)
        return gaps

    def checks_by_score(self, score: int) -> int:
        count = 0
        for cs in self.category_scores:
            for check in cs.checks:
                if check.score == score:
                    count += 1
        return count


def calculate_category_score(category_cls, checks: list[Check]) -> CategoryScore:
    max_score = len(checks) * 3
    raw_score = sum(c.score for c in checks)
    return CategoryScore(
        name=category_cls.name,
        slug=category_cls.slug,
        weight=category_cls.weight,
        checks=checks,
        max_score=max_score,
        raw_score=raw_score,
    )


def calculate_assessment(
    category_scores: list[CategoryScore],
    organization: str = "",
    assessment_date: str = "",
) -> AssessmentScore:
    return AssessmentScore(
        category_scores=category_scores,
        organization=organization,
        assessment_date=assessment_date,
    )
