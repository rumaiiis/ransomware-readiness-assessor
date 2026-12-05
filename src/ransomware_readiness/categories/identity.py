"""Identity and access management assessment checks."""

from ransomware_readiness.categories.backup import Check


class IdentityCategory:
    name = "Identity & Access"
    slug = "identity"
    weight = 0.15
    icon = "key"

    @staticmethod
    def get_checks() -> list[Check]:
        return [
            Check(
                id="IAM-001",
                title="Admin Account MFA",
                description="Multi-factor authentication on all administrative accounts.",
                question="Is MFA enforced on all administrative accounts?",
                remediation="Enforce MFA on all admin accounts without exceptions. Use phishing-resistant MFA (FIDO2, hardware keys) for privileged accounts.",
                nist_csf="PR.AC-7",
                cis_control=6,
                risk_weight=1.5,
            ),
            Check(
                id="IAM-002",
                title="VPN/Remote Access MFA",
                description="MFA required for VPN and remote access connections.",
                question="Is MFA required for VPN and all remote access methods?",
                remediation="Enforce MFA on VPN gateways and remote access portals. Include RDP gateway, SSH bastion, and cloud console access.",
                nist_csf="PR.AC-7",
                cis_control=6,
                risk_weight=1.4,
            ),
            Check(
                id="IAM-003",
                title="Privileged Access Management",
                description="PAM solution for privileged credential vaulting and session recording.",
                question="Is a PAM solution deployed for privileged credential management?",
                remediation="Deploy PAM for all privileged accounts. Vault credentials with automatic rotation. Record privileged sessions for audit.",
                nist_csf="PR.AC-4",
                cis_control=6,
                risk_weight=1.3,
            ),
            Check(
                id="IAM-004",
                title="Service Account Management",
                description="Service accounts inventoried with regular credential rotation.",
                question="Are service accounts inventoried with regular password rotation?",
                remediation="Maintain a complete service account inventory. Rotate service account passwords per policy (90 days max). Restrict interactive logon for service accounts.",
                nist_csf="PR.AC-1",
                cis_control=5,
                risk_weight=1.2,
            ),
            Check(
                id="IAM-005",
                title="Password Policy",
                description="Strong password policy enforcing length, complexity, and history.",
                question="Is a strong password policy enforced (14+ chars, complexity, history)?",
                remediation="Enforce minimum 14-character passwords. Enable password history (24 passwords). Consider passphrase policies over complexity requirements.",
                nist_csf="PR.AC-1",
                cis_control=5,
                risk_weight=1.0,
            ),
            Check(
                id="IAM-006",
                title="Stale Account Cleanup",
                description="Regular identification and disabling of inactive accounts.",
                question="Are stale and inactive accounts identified and disabled regularly?",
                remediation="Disable accounts inactive for 90+ days automatically. Review disabled accounts quarterly for removal. Alert on reactivation of disabled accounts.",
                nist_csf="PR.AC-1",
                cis_control=5,
                risk_weight=1.1,
            ),
            Check(
                id="IAM-007",
                title="Just-In-Time Admin Access",
                description="Time-limited admin access granted on demand rather than standing.",
                question="Is just-in-time (JIT) access used for administrative privileges?",
                remediation="Implement JIT access for admin roles. Set maximum elevation periods (4-8 hours). Require approval workflows for privilege elevation.",
                nist_csf="PR.AC-4",
                cis_control=6,
                risk_weight=1.2,
            ),
            Check(
                id="IAM-008",
                title="Conditional Access Policies",
                description="Risk-based access policies considering device, location, and behavior.",
                question="Are conditional access policies enforced based on risk signals?",
                remediation="Implement conditional access with device compliance, location, and risk-based signals. Block access from non-compliant devices and impossible travel locations.",
                nist_csf="PR.AC-7",
                cis_control=6,
                risk_weight=1.0,
            ),
            Check(
                id="IAM-009",
                title="Break-Glass Account Procedures",
                description="Emergency access accounts with monitored usage procedures.",
                question="Are break-glass accounts configured with documented procedures?",
                remediation="Create dedicated break-glass accounts. Store credentials in physical safes. Alert on any break-glass account usage. Test procedures semi-annually.",
                nist_csf="PR.AC-4",
                cis_control=5,
                risk_weight=0.9,
            ),
            Check(
                id="IAM-010",
                title="Directory Service Hardening",
                description="Active Directory or identity provider hardened per security benchmarks.",
                question="Is Active Directory (or equivalent IdP) hardened per CIS benchmarks?",
                remediation="Apply CIS benchmarks for AD hardening. Protect domain controllers with Tier 0 isolation. Monitor AD replication, schema changes, and group modifications.",
                nist_csf="PR.AC-4",
                cis_control=5,
                risk_weight=1.3,
            ),
        ]
