VENV?=$(CURDIR)/.venv
ACTIVATE=. $(VENV)/bin/activate

.PHONY: check
check:
	@if [ ! -d "$(VENV)" ]; then echo "Virtualenv missing at $(VENV)" && exit 1; fi
	@$(ACTIVATE) && mypy backend/src && pytest
