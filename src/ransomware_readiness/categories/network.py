"""Network segmentation assessment checks."""

from ransomware_readiness.categories.backup import Check


class NetworkCategory:
    name = "Network Segmentation"
    slug = "network"
    weight = 0.15
    icon = "network"

    @staticmethod
    def get_checks() -> list[Check]:
        return [
            Check(
                id="NET-001",
                title="Network Zones Defined",
                description="Distinct network zones (DMZ, internal, management) with documented boundaries.",
                question="Are network zones (DMZ, internal, management) defined and documented?",
                remediation="Define and document network zones with clear boundaries. Implement firewall rules between zones. Review zone architecture annually.",
                nist_csf="PR.AC-5",
                cis_control=12,
                risk_weight=1.2,
            ),
            Check(
                id="NET-002",
                title="Micro-Segmentation",
                description="Granular network segmentation beyond traditional VLANs.",
                question="Is micro-segmentation deployed for critical workloads?",
                remediation="Deploy micro-segmentation for high-value assets. Use host-based firewall policies or SDN controls to restrict east-west traffic.",
                nist_csf="PR.AC-5",
                cis_control=12,
                risk_weight=1.1,
            ),
            Check(
                id="NET-003",
                title="Lateral Movement Controls",
                description="Controls preventing unauthorized lateral movement between segments.",
                question="Are lateral movement controls enforced between network segments?",
                remediation="Block unnecessary inter-segment traffic. Restrict RDP, SMB, WinRM to authorized paths. Monitor for anomalous lateral traffic patterns.",
                nist_csf="PR.AC-5",
                cis_control=12,
                risk_weight=1.4,
            ),
            Check(
                id="NET-004",
                title="Admin Network Isolation",
                description="Management network isolated from user and production networks.",
                question="Is the administrative network isolated from user and production networks?",
                remediation="Create a dedicated management VLAN/subnet. Restrict admin tool access to this network. Require VPN or jump host for management access.",
                nist_csf="PR.AC-5",
                cis_control=12,
                risk_weight=1.3,
            ),
            Check(
                id="NET-005",
                title="Backup Network Isolation",
                description="Backup infrastructure on a separate network from production.",
                question="Is the backup network isolated from production networks?",
                remediation="Place backup servers on a dedicated network segment. Restrict access to backup ports from production. Use separate credentials for backup network access.",
                nist_csf="PR.AC-5",
                cis_control=11,
                risk_weight=1.5,
            ),
            Check(
                id="NET-006",
                title="Internet-Facing Services Minimized",
                description="Attack surface reduction for internet-exposed services.",
                question="Are internet-facing services minimized and hardened?",
                remediation="Inventory all internet-facing services. Remove unnecessary exposures. Place remaining services behind WAF/reverse proxy. Conduct regular external scans.",
                nist_csf="PR.AC-5",
                cis_control=12,
                risk_weight=1.2,
            ),
            Check(
                id="NET-007",
                title="VPN/Remote Access Segmented",
                description="Remote access connections landing in controlled network segments.",
                question="Are VPN and remote access connections segmented from internal networks?",
                remediation="Route VPN connections through a dedicated network segment. Apply conditional access policies based on device posture. Limit accessible resources per user role.",
                nist_csf="PR.AC-3",
                cis_control=12,
                risk_weight=1.1,
            ),
            Check(
                id="NET-008",
                title="IoT/OT Network Separation",
                description="IoT and OT devices on isolated network segments.",
                question="Are IoT and OT devices on separate network segments?",
                remediation="Create dedicated network segments for IoT and OT devices. Block IoT-to-corporate lateral traffic. Monitor IoT segments for anomalous behavior.",
                nist_csf="PR.AC-5",
                cis_control=12,
                risk_weight=1.0,
            ),
            Check(
                id="NET-009",
                title="DNS Filtering/Sinkholing",
                description="DNS-level filtering blocking known malicious domains.",
                question="Is DNS filtering or sinkholing deployed to block malicious domains?",
                remediation="Deploy DNS filtering across all network segments. Block known C2 domains and malware distribution sites. Log DNS queries for threat hunting.",
                nist_csf="DE.CM-1",
                cis_control=9,
                risk_weight=1.0,
            ),
            Check(
                id="NET-010",
                title="Network Traffic Monitoring",
                description="Monitoring for anomalous network traffic patterns.",
                question="Is network traffic monitored for anomalous patterns (beaconing, large transfers)?",
                remediation="Deploy NDR or IDS/IPS on key network segments. Monitor for beaconing, large data transfers, and unusual protocol usage. Alert on baseline deviations.",
                nist_csf="DE.CM-1",
                cis_control=13,
                risk_weight=1.1,
            ),
        ]
