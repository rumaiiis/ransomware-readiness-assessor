# Getting Started

## Prerequisites

- Python 3.10 or later
- pip package manager

## Installation

### From source

```bash
git clone https://github.com/rumaiiis/ransomware-readiness-assessor.git
cd ransomware-readiness-assessor
pip install -e .
```

### With Docker

```bash
docker build -t ransomware-readiness .
```

## Your first assessment

### Demo mode

The fastest way to see the tool in action. Demo mode uses synthetic answers to generate a full report:

```bash
ransomware-readiness demo -o demo_report.html
```

This produces a scored HTML report with all 70 checks pre-filled. Open `demo_report.html` in a browser to explore the charts, heatmaps, and remediation roadmap.

### Interactive assessment

Run a live assessment by answering each check in the terminal:

```bash
ransomware-readiness assess --org "Your Organization" -o report.html
```

The CLI walks through all 70 checks, organized by category. For each check you enter a score (0-3) based on your environment's posture.

### Assessment from YAML file

For repeatable assessments, prepare answers in a YAML file:

```bash
# Export a blank template
ransomware-readiness export-template -o answers.yml

# Edit answers.yml with your scores
# Then run the assessment
ransomware-readiness assess --input answers.yml --org "Acme Corp" -o report.html
```

### Quick check

Run only the highest-weight critical checks for a rapid pulse:

```bash
ransomware-readiness quick-check --org "Your Organization" -o quick_report.html
```

## Docker usage

```bash
# Demo report
docker run --rm -v $(pwd)/output:/app/output ransomware-readiness \
  demo -o /app/output/report.html

# Interactive assessment
docker run --rm -it -v $(pwd)/output:/app/output ransomware-readiness \
  assess --org "Acme Corp" -o /app/output/report.html
```

## Understanding the report

The HTML report has several sections:

1. **Cover page** -- Organization name, date, confidentiality marking
2. **Executive summary** -- Overall score gauge, maturity level, key metrics
3. **Category breakdown** -- Radar chart and bar chart showing per-category scores
4. **NIST CSF heatmap** -- Coverage across Identify/Protect/Detect/Respond/Recover
5. **CIS Controls matrix** -- Per-control progress bars
6. **Remediation roadmap** -- Top gaps sorted by risk reduction impact
7. **Detailed findings** -- Per-category check status with specific recommendations

## Next steps

- Read the [CLI Reference](cli-reference.md) for all available commands and flags
- See [Configuration](configuration.md) for YAML answer file format and customization
- Check the [Architecture](architecture.md) to understand the codebase
