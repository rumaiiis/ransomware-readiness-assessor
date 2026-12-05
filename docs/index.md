# Ransomware Readiness Assessor

Evaluate your organization's ransomware preparedness with a structured assessment across 70 security checks mapped to NIST CSF and CIS Controls.

## Overview

This tool provides a systematic way to measure ransomware readiness across 8 weighted categories. Each check is scored 0-3, mapped to NIST CSF functions and CIS Controls, and compiled into a professional HTML report with SVG charts and a prioritized remediation roadmap.

## Assessment categories

| Category | Checks | Weight | Focus |
|----------|--------|--------|-------|
| Backup & Recovery | 12 | 25% | Frequency, air-gap, immutability, RTO/RPO, testing |
| Network Segmentation | 10 | 15% | Zones, micro-seg, lateral movement, backup isolation |
| Endpoint Protection | 10 | 15% | EDR, app control, PowerShell, patching, logging |
| Identity & Access | 10 | 15% | MFA, PAM, service accounts, JIT, directory hardening |
| Incident Response | 8 | 12% | IR plans, ransomware playbook, tabletop, retainer |
| Recovery Procedures | 8 | 10% | Rebuild docs, priority list, clean images, BCP |
| Security Awareness | 6 | 4% | Phishing sims, ransomware training, social engineering |
| Governance & Policy | 6 | 4% | Cyber insurance, payment policy, risk assessments |

## Scoring model

Each check is scored on a 4-point scale:

- **0** -- Not Implemented
- **1** -- Partially Implemented
- **2** -- Implemented (Not Tested)
- **3** -- Implemented & Validated

Category scores are weighted and combined into an overall maturity rating:

| Range | Level | Action |
|-------|-------|--------|
| 0-25% | Critical | Immediate action required |
| 26-50% | Low | Significant gaps -- prioritize remediation |
| 51-70% | Moderate | Key areas need improvement |
| 71-85% | Good | Minor gaps to address |
| 86-100% | Strong | Maintain and validate |

## Framework mapping

Every check maps to:

- **NIST CSF** functions: Identify, Protect, Detect, Respond, Recover
- **CIS Controls v8**: Controls 1-18 with specific sub-controls

## Report output

HTML reports include:

- Executive summary with gauge chart
- Category breakdown with radar and bar charts
- NIST CSF coverage heatmap
- CIS Controls coverage matrix
- Remediation roadmap prioritized by risk weight
- Per-category detail with check status and recommendations

All charts are inline SVG -- no JavaScript, no external dependencies. Print-friendly for PDF export.

## Quick links

- [Getting Started](getting-started.md) -- Installation, first run, demo mode
- [CLI Reference](cli-reference.md) -- All commands and flags
- [Architecture](architecture.md) -- Project structure and module details
- [Configuration](configuration.md) -- Answer files and customization
