"""Security awareness assessment checks."""

from ransomware_readiness.categories.backup import Check


class AwarenessCategory:
    name = "Security Awareness"
    slug = "awareness"
    weight = 0.04
    icon = "users"

    @staticmethod
    def get_checks() -> list[Check]:
        return [
            Check(
                id="AWR-001",
                title="Phishing Simulation Program",
                description="Regular phishing simulations with tracking and follow-up training.",
                question="Is a phishing simulation program conducted regularly (monthly/quarterly)?",
                remediation="Run phishing simulations at least quarterly. Track click rates and report rates by department. Provide targeted training for repeat clickers.",
                nist_csf="PR.AT-1",
                cis_control=14,
                risk_weight=1.1,
            ),
            Check(
                id="AWR-002",
                title="Ransomware Awareness Training",
                description="Specific training on ransomware threats and response.",
                question="Is ransomware-specific awareness training provided to all staff?",
                remediation="Include ransomware scenarios in annual security training. Cover common infection vectors (phishing, drive-by downloads, USB). Teach staff how to report suspicious activity.",
                nist_csf="PR.AT-1",
                cis_control=14,
                risk_weight=1.0,
            ),
            Check(
                id="AWR-003",
                title="Suspicious Activity Reporting",
                description="Clear process for staff to report suspicious activity.",
                question="Is there a clear, easy process for reporting suspicious activity?",
                remediation="Provide a simple reporting mechanism (button, email alias, phone number). Acknowledge reports promptly. Track reporting rates as a security culture metric.",
                nist_csf="PR.AT-1",
                cis_control=14,
                risk_weight=0.9,
            ),
            Check(
                id="AWR-004",
                title="Social Engineering Testing",
                description="Testing staff resistance to social engineering attacks.",
                question="Are social engineering resistance tests conducted beyond email phishing?",
                remediation="Conduct vishing (phone), pretexting, and physical social engineering tests. Use results to improve training. Test across departments and seniority levels.",
                nist_csf="PR.AT-1",
                cis_control=14,
                risk_weight=0.8,
            ),
            Check(
                id="AWR-005",
                title="Executive Awareness Briefings",
                description="Regular security briefings for executive leadership.",
                question="Are executive leadership provided regular security threat briefings?",
                remediation="Brief executives quarterly on current ransomware threats. Include industry-specific threat intelligence. Discuss organizational risk posture and investment priorities.",
                nist_csf="PR.AT-1",
                cis_control=14,
                risk_weight=0.8,
            ),
            Check(
                id="AWR-006",
                title="New Hire Security Onboarding",
                description="Security awareness training as part of employee onboarding.",
                question="Is security awareness training part of the employee onboarding process?",
                remediation="Include security training in onboarding for all roles. Cover acceptable use, phishing awareness, incident reporting, and data handling. Require completion before system access.",
                nist_csf="PR.AT-1",
                cis_control=14,
                risk_weight=0.7,
            ),
        ]
