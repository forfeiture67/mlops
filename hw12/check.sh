set -eu
python -m ruff check --select F hw06 hw07 hw08 hw13 hw15
python -m pytest hw08 -v --cov=hw08.api --cov-report=term-missing --cov-report=xml --junitxml=tests.xml
