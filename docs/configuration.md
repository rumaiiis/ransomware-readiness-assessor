# Configuration

## Answer files

The primary configuration mechanism is the YAML answers file. Export a blank template:

```bash
ransomware-readiness export-template -o answers.yml
```

### File structure

```yaml
organization: "Acme Corp"
assessment_date: "2026-12-05"
assessor: "Security Team"
answers:
  # Backup & Recovery (12 checks)
  backup_frequency: 3          # 0-3 score
  backup_offline_copies: 2
  backup_encryption: 3
  backup_testing: 1
  backup_coverage: 2
  backup_immutable: 0
  backup_monitoring: 2
  backup_geographic: 1
  backup_retention: 3
  backup_access_controls: 2
  backup_rto_defined: 2
  backup_rpo_defined: 2

  # Network Segmentation (10 checks)
  network_zones: 2
  network_microseg: 1
  # ... remaining checks
```

### Score definitions

| Score | Label | Meaning |
|-------|-------|---------|
| 0 | Not Implemented | Control does not exist |
| 1 | Partially Implemented | Control exists but incomplete or inconsistent |
| 2 | Implemented (Not Tested) | Control is in place but has not been validated |
| 3 | Implemented & Validated | Control is in place and has been tested or audited |

## Category weights

Weights determine how much each category contributes to the overall score. The defaults reflect the relative importance of each domain in ransomware defense:

| Category | Weight |
|----------|--------|
| Backup & Recovery | 25% |
| Network Segmentation | 15% |
| Endpoint Protection | 15% |
| Identity & Access | 15% |
| Incident Response | 12% |
| Recovery Procedures | 10% |
| Security Awareness | 4% |
| Governance & Policy | 4% |

Backup & Recovery carries the highest weight because validated backups are the single most effective ransomware mitigation.

## Framework mappings

### NIST CSF

Each check maps to one of five NIST Cybersecurity Framework functions:

- **Identify (ID)** -- asset management, risk assessment, governance
- **Protect (PR)** -- access control, awareness, data security
- **Detect (DE)** -- monitoring, anomaly detection
- **Respond (RS)** -- IR planning, communications, analysis
- **Recover (RC)** -- recovery planning, improvements

### CIS Controls v8

Checks map to CIS Controls 1-18 with specific sub-controls. The report shows per-control coverage as progress bars.

## Environment variables

| Variable | Description | Default |
|----------|-------------|---------|
| `RRA_OUTPUT_DIR` | Default directory for report output | Current directory |
| `RRA_LOG_LEVEL` | Logging verbosity (`DEBUG`, `INFO`, `WARNING`) | `INFO` |

## Docker configuration

Mount volumes for input/output:

```bash
docker run --rm \
  -v $(pwd)/answers.yml:/app/answers.yml \
  -v $(pwd)/output:/app/output \
  ransomware-readiness assess \
    --input /app/answers.yml \
    --org "Acme Corp" \
    -o /app/output/report.html
```
