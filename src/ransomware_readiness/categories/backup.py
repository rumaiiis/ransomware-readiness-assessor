"""Backup and recovery assessment checks."""

from dataclasses import dataclass, field


@dataclass
class Check:
    id: str
    title: str
    description: str
    question: str
    remediation: str
    nist_csf: str
    cis_control: int
    risk_weight: float = 1.0
    score: int = 0


class BackupCategory:
    name = "Backup & Recovery"
    slug = "backup"
    weight = 0.25
    icon = "shield-check"

    @staticmethod
    def get_checks() -> list[Check]:
        return [
            Check(
                id="BKP-001",
                title="Backup Frequency",
                description="Regular backup schedule for critical systems and data.",
                question="How frequently are backups performed for critical systems?",
                remediation="Implement daily incremental and weekly full backups for all critical systems. Automate the backup schedule and monitor for failures.",
                nist_csf="PR.IP-4",
                cis_control=11,
                risk_weight=1.2,
            ),
            Check(
                id="BKP-002",
                title="Offline/Air-Gapped Copies",
                description="Backup copies stored offline or air-gapped from the network.",
                question="Are offline or air-gapped backup copies maintained?",
                remediation="Maintain at least one backup copy in an air-gapped or offline location. Rotate media on a defined schedule and verify integrity after each rotation.",
                nist_csf="PR.IP-4",
                cis_control=11,
                risk_weight=1.5,
            ),
            Check(
                id="BKP-003",
                title="Backup Encryption",
                description="Encryption of backup data at rest and in transit.",
                question="Are backups encrypted both at rest and in transit?",
                remediation="Enable AES-256 encryption for backup data at rest. Use TLS 1.2+ for backup data in transit. Manage encryption keys separately from backup media.",
                nist_csf="PR.DS-1",
                cis_control=11,
                risk_weight=1.0,
            ),
            Check(
                id="BKP-004",
                title="Backup Testing Schedule",
                description="Regular restore drills to validate backup integrity.",
                question="How often are backup restore drills conducted?",
                remediation="Conduct quarterly restore tests for critical systems. Document results and track time-to-restore metrics. Test full and partial restore scenarios.",
                nist_csf="PR.IP-4",
                cis_control=11,
                risk_weight=1.3,
            ),
            Check(
                id="BKP-005",
                title="Backup Coverage",
                description="All critical assets identified and included in backup scope.",
                question="Are all critical assets identified and covered by backup policies?",
                remediation="Maintain an asset inventory with criticality ratings. Map each critical asset to a backup policy. Review coverage quarterly and after infrastructure changes.",
                nist_csf="ID.AM-5",
                cis_control=11,
                risk_weight=1.1,
            ),
            Check(
                id="BKP-006",
                title="Immutable Backup Storage",
                description="Write-once storage preventing backup modification or deletion.",
                question="Is immutable or WORM storage used for backup copies?",
                remediation="Deploy immutable storage (WORM, object lock) for at least one backup tier. Set retention locks that prevent deletion even by administrators.",
                nist_csf="PR.DS-1",
                cis_control=11,
                risk_weight=1.4,
            ),
            Check(
                id="BKP-007",
                title="Backup Monitoring and Alerting",
                description="Automated monitoring of backup job status with failure alerts.",
                question="Are backup jobs monitored with automated failure alerts?",
                remediation="Implement centralized backup monitoring. Configure alerts for job failures, missed schedules, and storage capacity thresholds. Review alerts daily.",
                nist_csf="DE.CM-3",
                cis_control=11,
                risk_weight=1.0,
            ),
            Check(
                id="BKP-008",
                title="Geographic Backup Distribution",
                description="Backup copies stored in geographically separate locations.",
                question="Are backups stored in geographically separate locations?",
                remediation="Maintain backup copies in at least two geographically separate locations. Consider different cloud regions or physical sites with distinct risk profiles.",
                nist_csf="PR.IP-4",
                cis_control=11,
                risk_weight=0.9,
            ),
            Check(
                id="BKP-009",
                title="Backup Retention Policy",
                description="Defined retention periods aligned with business and regulatory needs.",
                question="Is a formal backup retention policy defined and enforced?",
                remediation="Define retention periods per data classification. Align with regulatory requirements (GDPR, HIPAA, PCI-DSS). Automate retention enforcement.",
                nist_csf="PR.IP-4",
                cis_control=11,
                risk_weight=0.8,
            ),
            Check(
                id="BKP-010",
                title="Backup Access Controls",
                description="Restricted access to backup systems with MFA and least privilege.",
                question="Are backup systems protected with MFA and least-privilege access?",
                remediation="Enforce MFA for all backup console access. Restrict backup admin privileges to dedicated accounts. Log and audit all backup system access.",
                nist_csf="PR.AC-7",
                cis_control=11,
                risk_weight=1.2,
            ),
            Check(
                id="BKP-011",
                title="Recovery Time Objective (RTO)",
                description="Defined and tested RTO for critical systems.",
                question="Are Recovery Time Objectives defined and tested for critical systems?",
                remediation="Define RTO for each critical system based on business impact. Validate RTOs through restore drills. Document and communicate RTOs to stakeholders.",
                nist_csf="ID.BE-5",
                cis_control=11,
                risk_weight=1.1,
            ),
            Check(
                id="BKP-012",
                title="Recovery Point Objective (RPO)",
                description="Defined RPO with backup frequency aligned to acceptable data loss.",
                question="Are Recovery Point Objectives defined with backup frequency aligned accordingly?",
                remediation="Define RPO for each critical data set. Ensure backup frequency meets RPO requirements. Use continuous replication for near-zero RPO systems.",
                nist_csf="ID.BE-5",
                cis_control=11,
                risk_weight=1.1,
            ),
        ]
