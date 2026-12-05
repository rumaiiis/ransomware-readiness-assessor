# Ransomware Readiness Assessor

[![CI](https://github.com/rumaiiis/ransomware-readiness-assessor/actions/workflows/ci.yml/badge.svg)](https://github.com/rumaiiis/ransomware-readiness-assessor/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-green?style=flat-square)
[![Docker](https://img.shields.io/badge/docker-ready-blue?style=flat-square)](https://hub.docker.com/r/rumaiiis/ransomware-readiness-assessor)
[![Docs](https://img.shields.io/badge/docs-mkdocs-blue?style=flat-square)](https://rumaiiis.github.io/ransomware-readiness-assessor)
[![CodeQL](https://github.com/rumaiiis/ransomware-readiness-assessor/actions/workflows/codeql.yml/badge.svg)](https://github.com/rumaiiis/ransomware-readiness-assessor/actions/workflows/codeql.yml)

Evaluate your organization's ransomware preparedness with a structured assessment across 70 security checks mapped to NIST CSF and CIS Controls. Generates scored HTML reports with SVG charts, remediation roadmaps, and framework coverage matrices.

<p align="center">
  <img src="assets/demo.svg" alt="Demo" width="800" />
</p>

## Why this exists

Ransomware readiness is hard to measure. Most organizations know they should be prepared, but lack a systematic way to evaluate their posture across backup, network, endpoint, identity, IR, and recovery domains. This tool provides a structured questionnaire-based assessment with weighted scoring, framework mapping, and professional report output -- usable for internal audits, board reporting, or gap analysis.

## Key features

- **70 security checks** across 8 categories (backup, network, endpoint, identity, IR, recovery, awareness, governance)
- **Weighted scoring engine** with category-level and overall maturity ratings (Critical / Low / Moderate / Good / Strong)
- **NIST CSF mapping** -- every check mapped to a CSF function (Identify, Protect, Detect, Respond, Recover)
- **CIS Controls mapping** -- checks mapped to CIS Controls v8 (1-18)
- **Professional HTML reports** with inline SVG gauge chart, radar chart, bar charts, heatmap, and coverage matrices
- **Remediation roadmap** prioritized by risk weight -- address high-impact gaps first
- **Multiple assessment modes** -- interactive CLI, YAML input file, quick-check (critical subset), or demo mode
- **Zero external dependencies** at runtime (only PyYAML) -- no cloud, no network, no data leaves your machine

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

## Scoring

Each check scored 0-3:

| Score | Meaning |
|-------|---------|
| 0 | Not Implemented |
| 1 | Partially Implemented |
| 2 | Implemented (Not Tested) |
| 3 | Implemented & Validated |

Overall maturity mapped from weighted percentage:

| Range | Level | Action |
|-------|-------|--------|
| 0-25% | Critical | Immediate action required |
| 26-50% | Low | Significant gaps -- prioritize remediation |
| 51-70% | Moderate | Key areas need improvement |
| 71-85% | Good | Minor gaps to address |
| 86-100% | Strong | Maintain and validate |

## Quick start

### Install

```bash
git clone https://github.com/rumaiiis/ransomware-readiness-assessor.git
cd ransomware-readiness-assessor
pip install -e .
```

### Generate a demo report

```bash
ransomware-readiness demo -o demo_report.html
```

### Run a full assessment (interactive)

```bash
ransomware-readiness assess --org "Your Organization" -o report.html
```

### Assess from a YAML answers file

```bash
ransomware-readiness assess --input samples/answers_example.yml --org "Acme Corp" -o report.html
```

### Quick check (critical subset only)

```bash
ransomware-readiness quick-check --org "Your Organization" -o quick_report.html
```

### Export blank answer template

```bash
ransomware-readiness export-template -o answers.yml
```

## Report contents

The HTML report includes:

- **Cover page** with organization name, date, and confidentiality marking
- **Executive summary** with overall score gauge (SVG), maturity level, and key metrics
- **Category breakdown** with radar/spider chart and horizontal bar chart
- **NIST CSF coverage heatmap** showing Identify/Protect/Detect/Respond/Recover coverage
- **CIS Controls coverage matrix** with per-control progress bars
- **Critical gaps remediation roadmap** prioritized by risk weight
- **Detailed per-category assessment** with check status badges and recommendations

All charts are inline SVG -- no JavaScript, no external dependencies. Reports are print-friendly for PDF export.

## Sample output

```
$ ransomware-readiness demo -o demo_report.html

[*] Ransomware Readiness Assessor v1.0.0
[*] Demo mode -- synthetic assessment data
[*] Organization: Demo Organization

  [PASS] Backup & Recovery           64.8%  (Moderate)
  [PASS] Network Segmentation        63.3%  (Moderate)
  [PASS] Endpoint Protection         66.7%  (Moderate)
  [PASS] Identity & Access           63.3%  (Moderate)
  [WARN] Incident Response           45.8%  (Low)
  [WARN] Recovery Procedures         50.0%  (Low)
  [PASS] Security Awareness          77.8%  (Good)
  [WARN] Governance & Policy         55.6%  (Moderate)

  Overall Score: 61.4% (Moderate)
  Total Checks: 70
  Implemented: 42
  Critical Gaps: 5

Report saved to: demo_report.html
```

## Docker

```bash
docker build -t ransomware-readiness .
docker run --rm -v $(pwd)/output:/app/output ransomware-readiness demo -o /app/output/report.html
```

## Tests

```bash
# Run full test suite
make test

# Run with coverage
python3 -m pytest tests/ -v --cov=ransomware_readiness --cov-report=term-missing
```

## Project structure

```
ransomware-readiness-assessor/
  src/ransomware_readiness/
    cli.py                  CLI entry point
    assessor.py             Main assessment engine
    scoring.py              Weighted scoring and maturity mapping
    frameworks.py           NIST CSF + CIS Controls mapping
    reporter.py             HTML report generator with SVG charts
    demo.py                 Demo mode synthetic answers
    categories/
      backup.py             12 backup and recovery checks
      network.py            10 network segmentation checks
      endpoint.py           10 endpoint protection checks
      identity.py           10 identity and access checks
      incident_response.py  8 incident response checks
      recovery.py           8 recovery procedure checks
      awareness.py          6 security awareness checks
      governance.py         6 governance and policy checks
  tests/                    40+ pytest tests
  samples/                  Example answers YAML and output
```

## Related projects

- [attack-simulation-framework](https://github.com/rumaiiis/attack-simulation-framework) -- Purple team adversary simulation with MITRE ATT&CK technique coverage
- [ir-playbook-runner](https://github.com/rumaiiis/ir-playbook-runner) -- Automated incident response playbook execution
- [detection-as-code](https://github.com/rumaiiis/detection-as-code) -- CI/CD pipeline for Sigma rule testing and SIEM deployment

## Author

**Rumais PP** -- Detection Engineer -- [rumaiiis.github.io](https://rumaiiis.github.io) -- [LinkedIn](https://www.linkedin.com/in/rumais-pp)

## License

MIT
