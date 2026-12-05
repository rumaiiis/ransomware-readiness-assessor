"""Command-line interface for ransomware readiness assessment."""

from __future__ import annotations

import argparse
import sys

import yaml

from ransomware_readiness import __version__
from ransomware_readiness.assessor import Assessor
from ransomware_readiness.reporter import generate_report
from ransomware_readiness.scoring import SCORE_LABELS


def cmd_assess(args: argparse.Namespace) -> None:
    assessor = Assessor(organization=args.org)

    if args.input:
        print(f"[*] Loading answers from {args.input}")
        assessor.load_from_yaml(args.input)
    else:
        assessor.run_interactive()

    score = assessor.calculate_scores()
    output = args.output or "readiness_report.html"
    generate_report(score, output)

    print(f"\n{'='*50}")
    print(f"  Overall Score: {score.overall_percentage:.1f}%")
    print(f"  Maturity Level: {score.maturity_level}")
    print(f"  Checks: {score.implemented_checks}/{score.total_checks} implemented")
    print(f"{'='*50}")
    print(f"\nReport saved to: {output}")


def cmd_demo(args: argparse.Namespace) -> None:
    assessor = Assessor(organization=args.org or "Demo Organization")
    assessor.load_demo()

    score = assessor.calculate_scores()
    output = args.output or "demo_report.html"
    generate_report(score, output)

    print(f"[*] Ransomware Readiness Assessor v{__version__}")
    print(f"[*] Demo mode -- synthetic assessment data")
    print(f"[*] Organization: {assessor.organization}")
    print()

    for cs in score.category_scores:
        status = "PASS" if cs.percentage >= 70 else "WARN" if cs.percentage >= 50 else "FAIL"
        print(f"  [{status}] {cs.name:<25s} {cs.percentage:5.1f}%  ({cs.maturity})")

    print()
    print(f"  Overall Score: {score.overall_percentage:.1f}% ({score.maturity_level})")
    print(f"  Total Checks: {score.total_checks}")
    print(f"  Implemented: {score.implemented_checks}")
    print(f"  Critical Gaps: {len(score.critical_gaps)}")
    print()
    print(f"Report saved to: {output}")


def cmd_quick_check(args: argparse.Namespace) -> None:
    assessor = Assessor(organization=args.org)
    assessor.run_quick_check()

    score = assessor.calculate_scores()
    output = args.output or "quick_report.html"
    generate_report(score, output)

    print(f"\n{'='*50}")
    print(f"  Quick Check Score: {score.overall_percentage:.1f}%")
    print(f"  Maturity Level: {score.maturity_level}")
    print(f"{'='*50}")
    print(f"\nReport saved to: {output}")


def cmd_export(args: argparse.Namespace) -> None:
    assessor = Assessor(organization=args.org or "")
    for cat_cls in __import__("ransomware_readiness.categories", fromlist=["ALL_CATEGORIES"]).ALL_CATEGORIES:
        assessor.category_checks[cat_cls.slug] = cat_cls.get_checks()

    data = assessor.export_answers_yaml()
    output = args.output or "answers_template.yml"
    with open(output, "w") as f:
        yaml.dump(data, f, default_flow_style=False, sort_keys=False)
    print(f"Answer template saved to: {output}")


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="ransomware-readiness",
        description="Ransomware Readiness Assessor -- evaluate organizational preparedness",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    p_assess = subparsers.add_parser("assess", help="Run a full readiness assessment")
    p_assess.add_argument("--org", required=True, help="Organization name")
    p_assess.add_argument("--input", "-i", help="YAML file with pre-filled answers")
    p_assess.add_argument("--output", "-o", help="Output HTML report path")

    p_demo = subparsers.add_parser("demo", help="Generate a demo report with synthetic data")
    p_demo.add_argument("--org", default="Demo Organization", help="Organization name")
    p_demo.add_argument("--output", "-o", help="Output HTML report path")

    p_quick = subparsers.add_parser("quick-check", help="Run critical checks only (subset)")
    p_quick.add_argument("--org", required=True, help="Organization name")
    p_quick.add_argument("--output", "-o", help="Output HTML report path")

    p_export = subparsers.add_parser("export-template", help="Export blank answer template")
    p_export.add_argument("--org", default="", help="Organization name")
    p_export.add_argument("--output", "-o", help="Output YAML path")

    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        sys.exit(1)

    commands = {
        "assess": cmd_assess,
        "demo": cmd_demo,
        "quick-check": cmd_quick_check,
        "export-template": cmd_export,
    }
    commands[args.command](args)


if __name__ == "__main__":
    main()
