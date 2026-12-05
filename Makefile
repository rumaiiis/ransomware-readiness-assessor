.PHONY: install test lint demo clean

install:
	pip install -e .

test:
	python3 -m pytest tests/ -v

test-cov:
	python3 -m pytest tests/ -v --cov=ransomware_readiness --cov-report=term-missing

lint:
	python3 -m ruff check src/ tests/

demo:
	python3 -m ransomware_readiness.cli demo -o demo_report.html

clean:
	rm -rf build/ dist/ *.egg-info src/*.egg-info
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -name "*.pyc" -delete
