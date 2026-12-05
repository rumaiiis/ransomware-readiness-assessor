"""Recovery procedures assessment checks."""

from ransomware_readiness.categories.backup import Check


class RecoveryCategory:
    name = "Recovery Procedures"
    slug = "recovery"
    weight = 0.10
    icon = "refresh"

    @staticmethod
    def get_checks() -> list[Check]:
        return [
            Check(
                id="REC-001",
                title="System Rebuild Procedures",
                description="Documented procedures for rebuilding systems from scratch.",
                question="Are system rebuild procedures documented for critical infrastructure?",
                remediation="Document step-by-step rebuild procedures for each critical system. Include configuration baselines, dependency lists, and validation checks. Test annually.",
                nist_csf="RC.RP-1",
                cis_control=11,
                risk_weight=1.2,
            ),
            Check(
                id="REC-002",
                title="Critical System Priority List",
                description="Prioritized recovery order for critical systems.",
                question="Is a prioritized recovery order defined for critical systems?",
                remediation="Rank systems by business criticality and dependency order. Identity infrastructure (AD, DNS) and security tools should recover first. Document dependencies between systems.",
                nist_csf="RC.RP-1",
                cis_control=11,
                risk_weight=1.1,
            ),
            Check(
                id="REC-003",
                title="Clean Image Repository",
                description="Maintained repository of verified clean system images.",
                question="Is a repository of clean, verified system images maintained?",
                remediation="Maintain gold images for each OS and server role. Store images offline or on immutable storage. Update images quarterly with latest patches. Verify image integrity with checksums.",
                nist_csf="RC.RP-1",
                cis_control=11,
                risk_weight=1.0,
            ),
            Check(
                id="REC-004",
                title="Recovery Testing",
                description="Full-scale recovery drills conducted periodically.",
                question="Are full recovery drills conducted to validate end-to-end restoration?",
                remediation="Conduct annual full-scale recovery tests. Simulate complete environment rebuild from backups. Measure actual RTO against targets. Document gaps and remediate.",
                nist_csf="RC.RP-1",
                cis_control=11,
                risk_weight=1.3,
            ),
            Check(
                id="REC-005",
                title="Alternate Communication Channels",
                description="Out-of-band communication methods for use during incidents.",
                question="Are out-of-band communication channels available for incident coordination?",
                remediation="Establish alternate communication channels (satellite phones, personal devices, alternate messaging platforms). Pre-configure contact lists. Test channels quarterly.",
                nist_csf="RS.CO-2",
                cis_control=17,
                risk_weight=0.9,
            ),
            Check(
                id="REC-006",
                title="Business Continuity Plan",
                description="BCP addressing operations during extended IT outages.",
                question="Does a business continuity plan address operations during extended IT outages?",
                remediation="Develop BCP covering manual procedures for critical business functions. Define trigger criteria for BCP activation. Test BCP annually with business stakeholders.",
                nist_csf="RC.RP-1",
                cis_control=17,
                risk_weight=1.0,
            ),
            Check(
                id="REC-007",
                title="Data Classification for Recovery",
                description="Data classified by criticality to guide recovery prioritization.",
                question="Is data classified by criticality to prioritize recovery efforts?",
                remediation="Classify data into tiers (mission-critical, important, standard). Map classification to recovery priorities. Align backup policies with data classification tiers.",
                nist_csf="ID.AM-5",
                cis_control=3,
                risk_weight=0.9,
            ),
            Check(
                id="REC-008",
                title="Vendor/Supply Chain Recovery",
                description="Recovery contacts and procedures for key vendors and suppliers.",
                question="Are vendor and supply chain recovery contacts and procedures documented?",
                remediation="Maintain a vendor contact list with emergency escalation paths. Document dependencies on SaaS and cloud providers. Verify vendor recovery SLAs annually.",
                nist_csf="RC.CO-3",
                cis_control=15,
                risk_weight=0.8,
            ),
        ]
