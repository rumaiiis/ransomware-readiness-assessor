# Architecture

## Project structure

```
ransomware-readiness-assessor/
  src/ransomware_readiness/
    __init__.py
    cli.py                  CLI entry point (argparse)
    assessor.py             Main assessment engine
    scoring.py              Weighted scoring and maturity mapping
    frameworks.py           NIST CSF + CIS Controls mapping tables
    reporter.py             HTML report generator with SVG charts
    demo.py                 Demo mode synthetic answers
    categories/
      __init__.py
      backup.py             12 backup and recovery checks
      network.py            10 network segmentation checks
      endpoint.py           10 endpoint protection checks
      identity.py           10 identity and access checks
      incident_response.py  8 incident response checks
      recovery.py           8 recovery procedure checks
      awareness.py          6 security awareness checks
      governance.py         6 governance and policy checks
  tests/                    72 pytest tests
  samples/                  Example answers YAML and output
```

## Module responsibilities

### cli.py

Entry point for all CLI commands. Parses arguments, delegates to `assessor.py` for assessment logic, and to `reporter.py` for output generation. Supports `assess`, `demo`, `quick-check`, and `export-template` subcommands.

### assessor.py

Orchestrates the assessment workflow:

1. Loads check definitions from category modules
2. Collects answers (interactive prompt, YAML file, or demo data)
3. Passes answers to `scoring.py` for weighted calculation
4. Passes scored results to `reporter.py` for HTML generation

### categories/

Each module defines its checks as a list of dictionaries with:

- `id` -- unique check identifier
- `name` -- human-readable check name
- `description` -- what the check evaluates
- `weight` -- relative importance within the category
- `nist_csf` -- mapped NIST CSF function
- `cis_control` -- mapped CIS Controls v8 control number

### scoring.py

Implements the weighted scoring engine:

- Per-check score: 0-3 scale
- Per-category score: weighted average of check scores, normalized to percentage
- Overall score: weighted average of category scores using category weights
- Maturity level: mapped from overall percentage to Critical/Low/Moderate/Good/Strong

### frameworks.py

Mapping tables for NIST CSF and CIS Controls. Each check is cross-referenced to framework controls for compliance reporting.

### reporter.py

Generates a self-contained HTML report with inline SVG charts:

- **Gauge chart** -- overall score dial
- **Radar chart** -- category comparison spider diagram
- **Bar charts** -- horizontal bars for category scores
- **Heatmap** -- NIST CSF function coverage grid
- **Progress bars** -- CIS Controls coverage per control

All SVG is generated inline using Python string formatting -- no JavaScript dependencies.

### demo.py

Provides synthetic assessment answers for demo mode. Scores are distributed to show a realistic "Moderate" maturity profile with intentional gaps in IR and Recovery categories.

## Data flow

```
User Input (CLI/YAML)
       |
       v
  assessor.py  <-- categories/*.py (check definitions)
       |
       v
  scoring.py   <-- frameworks.py (NIST/CIS mappings)
       |
       v
  reporter.py  --> HTML report (self-contained, print-friendly)
```

## Testing

Tests are organized by module:

- `test_assessor.py` -- assessment workflow
- `test_scoring.py` -- scoring calculations
- `test_frameworks.py` -- framework mappings
- `test_reporter.py` -- HTML report generation
- `test_categories.py` -- check definitions
- `test_cli.py` -- CLI interface
- `test_demo.py` -- demo mode
