# target, --strict, and --pure come from [tool.coconut] in pyproject.toml
COCONUT = coconut "prelude-source" prelude --jobs sys
# the source needs fixes on Coconut's develop branch that aren't on PyPI yet
COCONUT_COMMIT = d94b41bbb4fc094da955864cb0a53e35f8dcf52b

.PHONY: all
all: test docs

.PHONY: setup
setup:
	python -m pip install -U setuptools wheel pip
	python -m pip install -U "coconut-develop[watch,pyright] @ git+https://github.com/evhub/coconut.git@$(COCONUT_COMMIT)" pytest

# compile and type check with Pyright
.PHONY: build
build:
	$(COCONUT) --pyright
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
