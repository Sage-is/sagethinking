.PHONY: install test build clean publish help check-version

help:
	@echo "Available commands:"
	@echo "  make install  - Install dependencies and set up venv"
	@echo "  make test     - Run verification examples"
	@echo "  make build    - Build the package (sdist and wheel)"
	@echo "  make clean    - Clean up build artifacts"
	@echo "  make publish  - Publish to PyPI (requires token)"

install:
	uv sync

test:
	uv run --with . examples/demo_basic.py
	uv run --with . examples/demo_journey.py

build: clean
	uv build

clean:
	rm -rf dist/
	rm -rf build/
	rm -rf *.egg-info

minor_release:
	# Start a minor release with incremented minor version
	git flow release start $$(git tag --sort=-v:refname | sed 's/^v//' | head -n 1 | awk -F'.' '{print $$1"."$$2+1".0"}') && echo "or use 'make release_finish' to finish the release"

patch_release:
	# Start a patch release with incremented patch version
	git flow release start $$(git tag --sort=-v:refname | sed 's/^v//' | head -n 1 | awk -F'.' '{print $$1"."$$2"."$$3+1}') && echo "or use 'make release_finish' to finish the release"

major_release:
	# Start a major release with incremented major version
	git flow release start $$(git tag --sort=-v:refname | sed 's/^v//' | head -n 1 | awk -F'.' '{print $$1+1".0.0"}') && echo "or use 'make release_finish' to finish the release"

hotfix:
	# Start a hotfix with incremented n.n.n.n version (incrementing the fourth number)
	git flow hotfix start $$(git tag --sort=-v:refname | sed 's/^v//' | head -n 1 | awk -F'.' '{print $$1"."$$2"."$$3"."$$4+1}') && echo "or use 'make hotfix_finish' to finish the hotfix"

release_finish:
	git flow release finish "$$(git branch --show-current | sed 's/release\///')" && git push origin develop && git push origin master && git push --tags && git checkout master

hotfix_finish:
	git flow hotfix finish "$$(git branch --show-current | sed 's/hotfix\///')" && git push origin develop && git push origin master && git push --tags && git checkout master

things_clean:
	git clean --exclude=!.env -Xdf

check-version:
	@echo "Checking version consistency..."
	@PROJECT_VERSION=$$(sed -n 's/^version = "\(.*\)"/\1/p' pyproject.toml); \
	GIT_TAG=$$(git describe --tags --abbrev=0 | sed 's/^v//'); \
	if [ "$$PROJECT_VERSION" != "$$GIT_TAG" ]; then \
		echo "Warning: pyproject.toml version ($$PROJECT_VERSION) does not match latest git tag ($$GIT_TAG)."; \
		echo "Proceeding, but ensure this is intended."; \
	else \
		echo "Version verified: $$PROJECT_VERSION matches tag v$$GIT_TAG"; \
	fi

check_clean:
	@if [ -n "$$(git status --porcelain)" ]; then \
		echo "Error: Working directory is not clean. Commit or stash changes first."; \
		exit 1; \
	fi

check_master:
	@if [ "$$(git branch --show-current)" != "master" ]; then \
		echo "Error: You must be on the 'master' branch to publish."; \
		exit 1; \
	fi

publish: check_clean check_master build check-version
	@echo "Publishing to PyPI..."
	uv publish
