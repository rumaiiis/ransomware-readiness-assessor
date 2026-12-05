"""Incident response readiness assessment checks."""

from ransomware_readiness.categories.backup import Check


class IncidentResponseCategory:
    name = "Incident Response"
    slug = "incident_response"
    weight = 0.12
    icon = "alert-triangle"

    @staticmethod
    def get_checks() -> list[Check]:
        return [
            Check(
                id="IR-001",
                title="IR Plan Documented and Tested",
                description="Formal incident response plan with regular testing.",
                question="Is an IR plan documented and tested at least annually?",
                remediation="Document a formal IR plan covering roles, communication, escalation, and evidence handling. Test the plan through tabletop exercises at least annually.",
                nist_csf="RS.RP-1",
                cis_control=17,
                risk_weight=1.3,
            ),
            Check(
                id="IR-002",
                title="Ransomware-Specific IR Playbook",
                description="Dedicated playbook for ransomware incident response.",
                question="Does a ransomware-specific incident response playbook exist?",
                remediation="Create a ransomware-specific playbook covering containment (network isolation, endpoint quarantine), evidence preservation, recovery procedures, and communication templates.",
                nist_csf="RS.RP-1",
                cis_control=17,
                risk_weight=1.5,
            ),
            Check(
                id="IR-003",
                title="Communication Plan",
                description="Internal and external communication procedures for incidents.",
                question="Is a communication plan defined for internal and external stakeholders during incidents?",
                remediation="Define communication templates and channels for incidents. Include internal escalation, executive notification, customer communication, and media response procedures.",
                nist_csf="RS.CO-2",
                cis_control=17,
                risk_weight=1.0,
            ),
            Check(
                id="IR-004",
                title="Legal/Regulatory Notification",
                description="Procedures for regulatory breach notification requirements.",
                question="Are legal and regulatory notification procedures documented?",
                remediation="Map applicable regulations and notification timelines (GDPR 72hr, state laws). Maintain legal counsel contacts. Pre-draft notification templates.",
                nist_csf="RS.CO-4",
                cis_control=17,
                risk_weight=1.1,
            ),
            Check(
                id="IR-005",
                title="Tabletop Exercises",
                description="Regular ransomware scenario tabletop exercises with key stakeholders.",
                question="Are ransomware tabletop exercises conducted with leadership participation?",
                remediation="Conduct ransomware tabletop exercises semi-annually. Include IT, security, legal, communications, and executive leadership. Document lessons learned and action items.",
                nist_csf="RS.RP-1",
                cis_control=17,
                risk_weight=1.2,
            ),
            Check(
                id="IR-006",
                title="Threat Intelligence Integration",
                description="Threat intelligence feeds informing detection and response.",
                question="Are threat intelligence feeds integrated into detection and response workflows?",
                remediation="Subscribe to ransomware-focused threat feeds (ISACs, CISA alerts). Integrate IOCs into SIEM and EDR. Track ransomware group TTPs relevant to your industry.",
                nist_csf="DE.CM-8",
                cis_control=13,
                risk_weight=0.9,
            ),
            Check(
                id="IR-007",
                title="Forensic Readiness",
                description="Evidence preservation capabilities and forensic tooling.",
                question="Are forensic readiness procedures in place for evidence preservation?",
                remediation="Deploy forensic imaging tools. Define evidence preservation procedures. Ensure adequate log retention (90+ days). Maintain chain-of-custody documentation templates.",
                nist_csf="RS.AN-3",
                cis_control=17,
                risk_weight=1.0,
            ),
            Check(
                id="IR-008",
                title="Third-Party IR Retainer",
                description="Pre-arranged contract with external incident response provider.",
                question="Is a third-party IR retainer in place for major incident support?",
                remediation="Establish an IR retainer with a qualified DFIR firm. Define SLAs for response time. Conduct annual readiness meetings. Pre-share environment documentation.",
                nist_csf="RS.RP-1",
                cis_control=17,
                risk_weight=1.1,
            ),
        ]
