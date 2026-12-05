# Contributing

Contributions welcome. Here's how to get started:

## Setup

```bash
git clone https://github.com/rumaiiis/ransomware-readiness-assessor.git
cd ransomware-readiness-assessor
pip install -e .
pip install pytest ruff
```

## Development

- Run tests: `make test`
- Lint: `make lint`
- Generate demo report: `make demo`

## Adding checks

Each category module in `src/ransomware_readiness/categories/` defines its checks. To add a new check:

1. Add a `Check` instance to the category's `get_checks()` method
2. Include NIST CSF and CIS Controls mappings
3. Write a clear remediation recommendation
4. Update demo scores in `demo.py`
5. Add tests for the new check

## Pull requests

- Keep changes focused
- Add tests for new functionality
- Run the full test suite before submitting
- Follow existing code style
