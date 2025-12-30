# Publishing Guide

We follow the **Git-Flow** branching model. This repository contains helper commands in the `Makefile` to streamline this process.

## Prerequisites

1.  **Git Flow**: Ensure `git-flow` is initialized (`git flow init -d`).
2.  **PyPI Token**: Ensure you have `UV_PUBLISH_TOKEN` set.

## Release Workflow

### 1. Start a Release
Decide on the type of release (patch, minor, or major) and run the corresponding command. This will:
1.  Check the latest git tag.
2.  Increment the version.
3.  Create a new `release/vX.Y.Z` branch.

```bash
# Choose one:
make patch_release   # v0.1.0 -> v0.1.1
make minor_release   # v0.1.0 -> v0.2.0
make major_release   # v0.1.0 -> v1.0.0
```

### 2. Prepare the Release
You are now on the release branch.
1.  **Update `pyproject.toml`**: Manually update the `version` string to match the release branch version.
2.  **Commit**: Commit the version bump.
    ```bash
    git add pyproject.toml
    git commit -m "Bump version to X.Y.Z"
    ```

### 3. Finish the Release
Run the finish target to merge changes into `master` and `develop`, and create the git tag.

```bash
make release_finish
```

### 4. Publish to PyPI
The `release_finish` command automatically checks out `master`. Now, with a clean state and version tag:

```bash
make publish
```

This command enforces:
*   You must be on `master`.
*   Working directory must be clean.
*   Builds the package.
*   Uploads to PyPI using `uv`.

## Hotfixes
For critical bugs on production (`master`):

1.  Start hotfix: `make hotfix`
2.  Fix bug and bump version in `pyproject.toml`.
3.  Finish hotfix: `make hotfix_finish`
4.  Publish: `make publish`
