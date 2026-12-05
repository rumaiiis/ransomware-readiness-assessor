"""Endpoint protection assessment checks."""

from ransomware_readiness.categories.backup import Check


class EndpointCategory:
    name = "Endpoint Protection"
    slug = "endpoint"
    weight = 0.15
    icon = "laptop"

    @staticmethod
    def get_checks() -> list[Check]:
        return [
            Check(
                id="EPP-001",
                title="EDR Deployment Coverage",
                description="EDR agent deployed to all endpoints including servers.",
                question="Is EDR deployed to all endpoints (workstations and servers)?",
                remediation="Deploy EDR to 100% of endpoints. Track coverage as a KPI. Address gaps in legacy systems with compensating controls.",
                nist_csf="DE.CM-4",
                cis_control=10,
                risk_weight=1.4,
            ),
            Check(
                id="EPP-002",
                title="EDR Behavioral Detection",
                description="EDR behavioral analysis and heuristic detection enabled.",
                question="Is EDR behavioral detection enabled (not just signature-based)?",
                remediation="Enable behavioral detection rules in EDR. Tune false positives rather than disabling detection. Enable auto-remediation for high-confidence threats.",
                nist_csf="DE.CM-4",
                cis_control=10,
                risk_weight=1.3,
            ),
            Check(
                id="EPP-003",
                title="Application Control",
                description="Application whitelisting or software restriction policies.",
                question="Is application whitelisting or software restriction deployed?",
                remediation="Implement application whitelisting on critical systems. Start with audit mode, then enforce. Maintain an approved application inventory.",
                nist_csf="PR.IP-1",
                cis_control=2,
                risk_weight=1.2,
            ),
            Check(
                id="EPP-004",
                title="PowerShell Hardening",
                description="PowerShell constrained language mode and script block logging.",
                question="Is PowerShell constrained language mode enabled with script block logging?",
                remediation="Enable constrained language mode via AppLocker or WDAC. Enable PowerShell script block logging and module logging. Forward logs to SIEM.",
                nist_csf="PR.IP-1",
                cis_control=2,
                risk_weight=1.1,
            ),
            Check(
                id="EPP-005",
                title="Macro Execution Policy",
                description="Office macro execution restricted by policy.",
                question="Are Office macros blocked or restricted by group policy?",
                remediation="Block macros from internet-downloaded files. Restrict macros to signed-only in production. Use ASR rules to block macro child processes.",
                nist_csf="PR.IP-1",
                cis_control=2,
                risk_weight=1.2,
            ),
            Check(
                id="EPP-006",
                title="Removable Media Controls",
                description="USB and removable media usage restricted by policy.",
                question="Are removable media devices (USB drives) controlled or restricted?",
                remediation="Block unauthorized USB storage devices via group policy. Allow only approved devices if business-required. Log all removable media activity.",
                nist_csf="PR.PT-2",
                cis_control=10,
                risk_weight=0.9,
            ),
            Check(
                id="EPP-007",
                title="Patch Management",
                description="Timely patching of OS and applications on all endpoints.",
                question="Is there a patch management process with defined SLAs for critical patches?",
                remediation="Patch critical vulnerabilities within 72 hours. Establish SLAs by severity. Track patch compliance as a KPI. Address unpatched systems weekly.",
                nist_csf="PR.IP-12",
                cis_control=7,
                risk_weight=1.3,
            ),
            Check(
                id="EPP-008",
                title="Endpoint Privilege Management",
                description="Local admin rights removed from standard user accounts.",
                question="Are local administrator rights removed from standard users?",
                remediation="Remove local admin rights from standard users. Deploy endpoint privilege management for elevation workflows. Monitor privilege escalation attempts.",
                nist_csf="PR.AC-4",
                cis_control=5,
                risk_weight=1.2,
            ),
            Check(
                id="EPP-009",
                title="Host-Based Firewall",
                description="Windows Firewall or equivalent enabled on all endpoints.",
                question="Is the host-based firewall enabled and configured on all endpoints?",
                remediation="Enable host-based firewall on all endpoints via group policy. Block inbound connections by default. Allow only required services per endpoint role.",
                nist_csf="PR.AC-5",
                cis_control=12,
                risk_weight=0.9,
            ),
            Check(
                id="EPP-010",
                title="Endpoint Logging to SIEM",
                description="Endpoint security logs forwarded to central SIEM.",
                question="Are endpoint logs (EDR, OS events) forwarded to a central SIEM?",
                remediation="Forward EDR alerts and key OS events to SIEM. Include process creation, authentication, PowerShell, and scheduled task events. Verify log arrival daily.",
                nist_csf="DE.CM-4",
                cis_control=8,
                risk_weight=1.1,
            ),
        ]
