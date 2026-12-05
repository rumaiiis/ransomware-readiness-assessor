"""Governance and policy assessment checks."""

from ransomware_readiness.categories.backup import Check


class GovernanceCategory:
    name = "Governance & Policy"
    slug = "governance"
    weight = 0.04
    icon = "clipboard"

    @staticmethod
    def get_checks() -> list[Check]:
        return [
            Check(
                id="GOV-001",
                title="Cybersecurity Insurance",
                description="Cyber insurance coverage including ransomware incidents.",
                question="Is cybersecurity insurance in place covering ransomware events?",
                remediation="Obtain cyber insurance with ransomware coverage. Review coverage limits against potential business impact. Understand policy exclusions and notification requirements.",
                nist_csf="ID.RM-2",
                cis_control=17,
                risk_weight=1.0,
            ),
            Check(
                id="GOV-002",
                title="Ransomware Payment Policy",
                description="Defined organizational stance on ransomware payment decisions.",
                question="Is a ransomware payment policy defined and approved by leadership?",
                remediation="Define an organizational position on ransom payments. Involve legal, executive, and board-level stakeholders. Document decision criteria and escalation procedures.",
                nist_csf="RS.RP-1",
                cis_control=17,
                risk_weight=0.9,
            ),
            Check(
                id="GOV-003",
                title="Regulatory Compliance Mapping",
                description="Security controls mapped to applicable regulatory requirements.",
                question="Are security controls mapped to applicable regulatory requirements?",
                remediation="Identify all applicable regulations (GDPR, HIPAA, PCI-DSS, NIS2). Map current controls to requirements. Track compliance gaps and remediation timelines.",
                nist_csf="ID.GV-3",
                cis_control=17,
                risk_weight=0.8,
            ),
            Check(
                id="GOV-004",
                title="Risk Assessment Schedule",
                description="Regular cybersecurity risk assessments conducted.",
                question="Are cybersecurity risk assessments conducted on a regular schedule?",
                remediation="Conduct formal risk assessments annually at minimum. Include ransomware-specific threat scenarios. Update risk register and treatment plans after each assessment.",
                nist_csf="ID.RA-1",
                cis_control=17,
                risk_weight=0.9,
            ),
            Check(
                id="GOV-005",
                title="Board/Executive Cyber Reporting",
                description="Regular cybersecurity posture reporting to board or executive leadership.",
                question="Is cybersecurity posture reported to the board or executive leadership regularly?",
                remediation="Provide quarterly cyber risk reports to executive leadership. Include key metrics (patch compliance, detection coverage, incident trends). Frame risks in business terms.",
                nist_csf="ID.GV-4",
                cis_control=17,
                risk_weight=0.7,
            ),
            Check(
                id="GOV-006",
                title="Third-Party Risk Management",
                description="Vendor and supply chain security risk assessment process.",
                question="Is a third-party risk management process in place for vendors?",
                remediation="Assess vendor security posture before onboarding. Require security questionnaires and evidence of controls. Review critical vendor risk annually. Include contract security clauses.",
                nist_csf="ID.SC-1",
                cis_control=15,
                risk_weight=0.9,
            ),
        ]
