.PHONY: install lint test smoke report grid

install:
	python -m venv .venv && . .venv/bin/activate && pip install -r requirements-dev.txt

lint:
	ruff check . && ruff format --check . && mypy demo_app scripts framework features

test:
	mkdir -p reports && behave -f html -o reports/behave-report.html -f progress

smoke:
	behave --tags=@smoke -f progress

report: test
	@echo "Open reports/behave-report.html in your browser"

grid:
	docker compose up --build --abort-on-container-exit --exit-code-from tests
