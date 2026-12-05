"""NIST CSF and CIS Controls framework mapping."""

from __future__ import annotations

from dataclasses import dataclass

NIST_CSF_FUNCTIONS = {
    "ID": "Identify",
    "PR": "Protect",
    "DE": "Detect",
    "RS": "Respond",
    "RC": "Recover",
}

NIST_CSF_CATEGORIES = {
    "ID.AM": "Asset Management",
    "ID.BE": "Business Environment",
    "ID.GV": "Governance",
    "ID.RA": "Risk Assessment",
    "ID.RM": "Risk Management Strategy",
    "ID.SC": "Supply Chain Risk Management",
    "PR.AC": "Identity Management and Access Control",
    "PR.AT": "Awareness and Training",
    "PR.DS": "Data Security",
    "PR.IP": "Information Protection Processes",
    "PR.PT": "Protective Technology",
    "DE.CM": "Security Continuous Monitoring",
    "RS.RP": "Response Planning",
    "RS.CO": "Communications",
    "RS.AN": "Analysis",
    "RC.RP": "Recovery Planning",
    "RC.CO": "Recovery Communications",
}

CIS_CONTROLS = {
    1: "Inventory and Control of Enterprise Assets",
    2: "Inventory and Control of Software Assets",
    3: "Data Protection",
    4: "Secure Configuration of Enterprise Assets and Software",
    5: "Account Management",
    6: "Access Control Management",
    7: "Continuous Vulnerability Management",
    8: "Audit Log Management",
    9: "Email and Web Browser Protections",
    10: "Malware Defenses",
    11: "Data Recovery",
    12: "Network Infrastructure Management",
    13: "Network Monitoring and Defense",
    14: "Security Awareness and Skills Training",
    15: "Service Provider Management",
    16: "Application Software Security",
    17: "Incident Response Management",
    18: "Penetration Testing",
}


@dataclass
class FrameworkCoverage:
    framework: str
    control_id: str
    control_name: str
    total_checks: int
    implemented_checks: int
    score_percentage: float


def get_nist_function(csf_ref: str) -> str:
    prefix = csf_ref.split(".")[0] if "." in csf_ref else csf_ref.split("-")[0]
    return NIST_CSF_FUNCTIONS.get(prefix, "Unknown")


def get_nist_category_name(csf_ref: str) -> str:
    parts = csf_ref.split("-")
    if len(parts) >= 2:
        cat_key = parts[0]
    else:
        cat_key = csf_ref
    return NIST_CSF_CATEGORIES.get(cat_key, csf_ref)


def get_cis_control_name(control_num: int) -> str:
    return CIS_CONTROLS.get(control_num, f"CIS Control {control_num}")


def map_nist_coverage(category_scores) -> dict[str, FrameworkCoverage]:
    nist_map: dict[str, list] = {}
    for cs in category_scores:
        for check in cs.checks:
            func = get_nist_function(check.nist_csf)
            if func not in nist_map:
                nist_map[func] = []
            nist_map[func].append(check)

    coverage = {}
    for func_name, checks in nist_map.items():
        total = len(checks)
        implemented = sum(1 for c in checks if c.score >= 2)
        pct = (implemented / total * 100) if total > 0 else 0
        coverage[func_name] = FrameworkCoverage(
            framework="NIST CSF",
            control_id=func_name,
            control_name=func_name,
            total_checks=total,
            implemented_checks=implemented,
            score_percentage=pct,
        )
    return coverage


def map_cis_coverage(category_scores) -> dict[int, FrameworkCoverage]:
    cis_map: dict[int, list] = {}
    for cs in category_scores:
        for check in cs.checks:
            ctrl = check.cis_control
            if ctrl not in cis_map:
                cis_map[ctrl] = []
            cis_map[ctrl].append(check)

    coverage = {}
    for ctrl_num, checks in sorted(cis_map.items()):
        total = len(checks)
        implemented = sum(1 for c in checks if c.score >= 2)
        pct = (implemented / total * 100) if total > 0 else 0
        coverage[ctrl_num] = FrameworkCoverage(
            framework="CIS Controls",
            control_id=str(ctrl_num),
            control_name=get_cis_control_name(ctrl_num),
            total_checks=total,
            implemented_checks=implemented,
            score_percentage=pct,
        )
    return coverage
