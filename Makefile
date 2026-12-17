# Busbar Admin API — Python SDK
#
# The client under busbar_admin/ is generated from openapi.json and committed so
# consumers install without regenerating. `make generate` re-derives it.

PYTHON ?= python
GENERATOR_VERSION := 0.30.0
CONFIG := openapi-python-client.yaml
SPEC := openapi.json
PACKAGE := busbar_admin
FORCE ?= 0
PUBLISH_FLAGS := $(if $(filter 1 true yes,$(FORCE)),--force,)
GENERATED := $(PACKAGE) setup.py GENERATED_CLIENT.md openapi.json

.PHONY: generate verify test install-generator check-generator clean

# Re-derive the committed client from the OpenAPI spec.
# Publication checks the staged snapshot against the current schema and pin under .sdk-generation.lock,
# then atomically replaces each artifact.
# The publisher keeps its recovery marker present until publication or rollback completes.
# Afterwards the diff against the committed client is printed (stat, then the first 200 lines), so drift is visible in the log.
generate: check-generator
	@set -eu; \
	stage=$$(mktemp -d .sdk-generation.XXXXXXXX); \
	trap 'if [ -e "$$stage/recovery-needed" ]; then echo "Backups retained in $$stage" >&2; else rm -rf "$$stage"; fi' EXIT; \
	trap 'exit 1' HUP INT TERM; \
	cp "$(SPEC)" "$$stage/canonical-openapi.json"; \
	sh scripts/check-openapi-sha256.sh "$$stage/canonical-openapi.json"; \
	$(PYTHON) scripts/prepare_spec.py "$$stage/canonical-openapi.json" "$$stage/openapi.json"; \
	$(PYTHON) -m openapi_python_client generate \
		--path "$$stage/openapi.json" \
		--meta setup \
		--config $(CONFIG) \
		--custom-template-path templates \
		--output-path "$$stage/project"; \
	$(PYTHON) -m ruff check --fix-only --quiet "$$stage/project"; \
	$(PYTHON) -m ruff format --quiet "$$stage/project"; \
	$(PYTHON) scripts/generate_compatibility.py "$$stage/project/$(PACKAGE)" "$$stage/canonical-openapi.json"; \
	$(PYTHON) scripts/hoist_parsers.py "$$stage/project/$(PACKAGE)"; \
	$(PYTHON) scripts/publish_generated.py "$$stage" "$(PACKAGE)" $(PUBLISH_FLAGS)
	@echo "Generated $(PACKAGE)/ from $(SPEC)."
	@git status --porcelain=v1 --untracked-files=all -- $(GENERATED) | head -50
	@git --no-pager diff --stat HEAD -- $(GENERATED) | tail -30
	@git --no-pager diff HEAD -- $(GENERATED) | head -200

# Refuse toolchain drift before touching generated sources.
check-generator:
	@test "$$($(PYTHON) -m openapi_python_client --version)" = "openapi-python-client version: $(GENERATOR_VERSION)" || { echo "Install the pinned generator with 'make install-generator'." >&2; exit 1; }

# Pin the generator (used by external GitLab CI `templates/sdk.yml@example-private/busbar-ci:main` + `make generate`).
install-generator:
	$(PYTHON) -m pip install -r requirements-dev.txt

# Run the unit test suite.
test:
	$(PYTHON) -m unittest discover -s tests

# Editable install + import smoke test.
verify:
	$(PYTHON) -m pip install -e .
	$(PYTHON) -c "from busbar_admin.api.default import get_api_v1_admin_info; from busbar_admin.models import InfoView; print('import OK; typed InfoView =', InfoView)"

clean:
	rm -rf build dist *.egg-info
