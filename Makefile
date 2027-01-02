# the version of Coconut that everything is compiled, formatted, and checked with; a new one
# can format or check things differently, so raise it along with whatever that changes
COCONUT_VERSION = 3.4.0.post0.dev144

# target, --strict, and --pure come from [tool.coconut] in pyproject.toml
COCONUT = coconut "prelude-source" prelude --jobs sys

# Pyright needs more memory for all of the modules than Node's default limit
export NODE_OPTIONS := --max-old-space-size=12288 $(NODE_OPTIONS)

# Pyright sometimes crashes ("Debug Failure. False expression: ..."), which says nothing
# about the code, so only then is it run again; what it finds always counts
PYRIGHT_LOG = .pyright.log
CRASHED = An internal error occurred while type checking

.PHONY: all
all: test docs

.PHONY: setup
setup:
	python -m pip install -U setuptools wheel pip
	python -m pip install -U "coconut-develop[watch,pyright]==$(COCONUT_VERSION)" pytest z3-solver

# compile and type check with Pyright
.PHONY: build
build: SHELL = bash -o pipefail
build:
	$(COCONUT) --pyright 2>&1 | tee $(PYRIGHT_LOG) || { \
		grep -q "$(CRASHED)" $(PYRIGHT_LOG) && $(COCONUT) --pyright; \
	}
	touch prelude/py.typed

# compile without type checking
.PHONY: build-fast
build-fast:
	$(COCONUT)
	touch prelude/py.typed

.PHONY: force
force:
	$(COCONUT) --force --pyright
	touch prelude/py.typed

.PHONY: install
install: build
	python -m pip install --no-deps -e .

.PHONY: test
test: install
	python -m pytest

.PHONY: test-fast
test-fast: build-fast
	python -m pytest

.PHONY: format
format:
	python -m coconut.formatter prelude-source

.PHONY: format-check
format-check:
	python -m coconut.formatter prelude-source --check

.PHONY: docs
docs: install
	mkdir -p docs
	cd docs && python -m pydoc -w prelude $$(cd .. && find prelude -name "*.py" ! -name "__coconut__.py" ! -path "*/tests/*" ! -name "__init__.py" | sed 's/\.py$$//; s#/#.#g') $$(cd .. && find prelude -mindepth 2 -name "__init__.py" ! -path "*/tests/*" | sed 's#/__init__\.py$$##; s#/#.#g')

.PHONY: package
package:
	python -m pip install -U build
	python -m build

.PHONY: upload
upload: clean build package
	python -m pip install -U twine
	twine upload ./dist/*

.PHONY: clean
clean:
	rm -rf ./dist ./build ./prelude ./__coconut_cache__ ./prelude-source/__coconut_cache__ ./*.egg-info
	-find . -name "*.pyc" -delete
	-find . -name "__pycache__" -delete

.PHONY: watch
watch: build
	$(COCONUT) --watch
