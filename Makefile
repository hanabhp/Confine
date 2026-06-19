.PHONY: check test validate manifest report figures all clean

all: check test figures manifest report validate

check:
	python --version
	python -c "import pandas, numpy, scipy, matplotlib; print('dependencies ok')"

test:
	PYTHONPATH=src pytest -q

figures:
	PYTHONPATH=src python scripts/make_figures.py

manifest:
	python scripts/generate_manifest.py

report:
	PYTHONPATH=src python scripts/generate_report.py

validate:
	PYTHONPATH=src python scripts/validate_artifact.py

clean:
	find . -name "__pycache__" -type d -prune -exec rm -rf {} +
	find . -name "*.pyc" -delete
