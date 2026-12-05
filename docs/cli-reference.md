# CLI Reference

All commands use the `ransomware-readiness` entry point.

## Commands

### `assess`

Run a full ransomware readiness assessment.

```bash
ransomware-readiness assess [OPTIONS]
```

| Flag | Description | Default |
|------|-------------|---------|
| `--org` | Organization name for the report | Required |
| `-o`, `--output` | Output HTML report path | `report.html` |
| `--input` | YAML answers file (skips interactive prompts) | None |
| `--format` | Output format (`html` or `json`) | `html` |

**Examples:**

```bash
# Interactive assessment
ransomware-readiness assess --org "Acme Corp" -o report.html

# From YAML answers file
ransomware-readiness assess --input answers.yml --org "Acme Corp" -o report.html

# JSON output
ransomware-readiness assess --org "Acme Corp" --format json -o report.json
```

### `demo`

Generate a demo report with synthetic assessment data. No prompts, no input needed.

```bash
ransomware-readiness demo [OPTIONS]
```

| Flag | Description | Default |
|------|-------------|---------|
| `-o`, `--output` | Output HTML report path | `demo_report.html` |

**Example:**

```bash
ransomware-readiness demo -o demo_report.html
```

### `quick-check`

Run a subset of critical checks only (highest-weight items from each category).

```bash
ransomware-readiness quick-check [OPTIONS]
```

| Flag | Description | Default |
|------|-------------|---------|
| `--org` | Organization name | Required |
| `-o`, `--output` | Output HTML report path | `quick_report.html` |

**Example:**

```bash
ransomware-readiness quick-check --org "Acme Corp" -o quick_report.html
```

### `export-template`

Export a blank YAML answers template for offline completion.

```bash
ransomware-readiness export-template [OPTIONS]
```

| Flag | Description | Default |
|------|-------------|---------|
| `-o`, `--output` | Output YAML path | `answers.yml` |

**Example:**

```bash
ransomware-readiness export-template -o answers.yml
```

## YAML answers format

The answers file uses a flat structure with check IDs as keys:

```yaml
organization: "Acme Corp"
answers:
  backup_frequency: 3
  backup_offline_copies: 2
  backup_encryption: 3
  backup_testing: 1
  # ... all 70 check IDs
```

Score values:

- `0` -- Not Implemented
- `1` -- Partially Implemented
- `2` -- Implemented (Not Tested)
- `3` -- Implemented & Validated

See `samples/answers_example.yml` for a complete reference.

## Exit codes

| Code | Meaning |
|------|---------|
| 0 | Success |
| 1 | Error (invalid input, missing file, etc.) |
