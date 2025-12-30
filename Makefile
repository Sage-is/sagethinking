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

VERSION_BUMP_SCRIPT=.scripts/bump_version.py

# Helper to get current version
CURRENT_VERSION=$(shell git describe --tags --abbrev=0 | sed 's/^v//')

minor_release: check_clean check_master
	@# Calculate new version
	$(eval NEW_VERSION := $(shell echo $(CURRENT_VERSION) | awk -F. '{print $$1"."$$2+1".0"}'))
	@echo "Bumping version: $(CURRENT_VERSION) -> $(NEW_VERSION)"
	
	@# Start Git Flow Release
	git flow release start $(NEW_VERSION)
	
	@# Update Files
	uv run python $(VERSION_BUMP_SCRIPT) --current_version $(CURRENT_VERSION) --new_version $(NEW_VERSION)
	
	@# Commit Bump
	git add pyproject.toml README.md
	git commit -m "Bump version to $(NEW_VERSION)"
	
	@echo "Release branch created and files updated. Verify and run 'make release_finish'"

patch_release: check_clean check_master
	@$(eval NEW_VERSION := $(shell echo $(CURRENT_VERSION) | awk -F. '{print $$1"."$$2"."$$3+1}'))
	@echo "Bumping version: $(CURRENT_VERSION) -> $(NEW_VERSION)"
	
	git flow release start $(NEW_VERSION)
	
	uv run python $(VERSION_BUMP_SCRIPT) --current_version $(CURRENT_VERSION) --new_version $(NEW_VERSION)
	
	git add pyproject.toml README.md
	git commit -m "Bump version to $(NEW_VERSION)"
	
	@echo "Release branch created and files updated. Verify and run 'make release_finish'"

major_release: check_clean check_master
	@$(eval NEW_VERSION := $(shell echo $(CURRENT_VERSION) | awk -F. '{print $$1+1".0.0"}'))
	@echo "Bumping version: $(CURRENT_VERSION) -> $(NEW_VERSION)"
	
	git flow release start $(NEW_VERSION)
	
	uv run python $(VERSION_BUMP_SCRIPT) --current_version $(CURRENT_VERSION) --new_version $(NEW_VERSION)
	
	git add pyproject.toml README.md
	git commit -m "Bump version to $(NEW_VERSION)"
	
	@echo "Release branch created and files updated. Verify and run 'make release_finish'"

hotfix: check_clean check_master
	@$(eval NEW_VERSION := $(shell echo $(CURRENT_VERSION) | awk -F. '{print $$1"."$$2"."$$3"."$$4+1}'))
	@echo "Starting hotfix for version: $(CURRENT_VERSION) -> $(NEW_VERSION)"
	
	git flow hotfix start $(NEW_VERSION)
	
	uv run python $(VERSION_BUMP_SCRIPT) --current_version $(CURRENT_VERSION) --new_version $(NEW_VERSION)
	
	git add pyproject.toml README.md
	git commit -m "Bump version to $(NEW_VERSION)"
	
	@echo "Hotfix branch created and files updated. Verify and run 'make hotfix_finish'"

release_finish:
	# Finish release and return to develop (Master is write-only!)
	git flow release finish "$$(git branch --show-current | sed 's/release\///')" && git push origin develop && git push origin master && git push --tags && git checkout develop

hotfix_finish:
	# Finish hotfix and return to develop (Master is write-only!)
	git flow hotfix finish "$$(git branch --show-current | sed 's/hotfix\///')" && git push origin develop && git push origin master && git push --tags && git checkout develop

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
		echo "Tip: git checkout master && make publish && git checkout develop"; \
		exit 1; \
	fi

publish: check_clean check_master build check-version
	@echo "Publishing to PyPI (from master)..."
	uv publish
