# Publishing Guide

We follow the **Git-Flow** branching model. This repository contains helper commands in the `Makefile` to streamline this process.

## Prerequisites

1.  **Git Flow**: Ensure `git-flow` is initialized (`git flow init -d`).
2.  **PyPI Token**: Ensure you have `UV_PUBLISH_TOKEN` set.

## Release Workflow

### 1. Start a Release
Decide on the type of release (patch, minor, or major) and run the corresponding command.

**What happens automatically:**
1.  Latest version is detected.
2.  New version is calculated.
3.  `pyproject.toml` and `README.md` are **automatically updated**.
4.  A new release branch is created and changes are **committed**.

```bash
# Choose one:
make patch_release   # v0.1.0 -> v0.1.1
make minor_release   # v0.1.0 -> v0.2.0
make major_release   # v0.1.0 -> v1.0.0
```

### 2. Verify
You are now on the release branch with the version already bumped.
Simply review the changes:
```bash
git diff HEAD~1
```

### 3. Finish the Release
Run the finish target to merge changes into `master` and `develop`, and create and push the git tag. This will also return you to the `develop` branch to continue working :D

```bash
make release_finish
```

### 4. Publish to PyPI
The `release_finish` command automatically checks out `develop` to keep your workspace ready for new work.

To publish, you must briefly switch to `master` (our production state), publish, and return to `develop`.

#TODO automatically publish from release_finish and hotfix_finish. This will require refactoring the Makefile's release_finish and hotfix_finish targets.

```bash
git checkout master
make publish
git checkout develop
```

This ensures `master` remains a "clean" branch that is only modified via releases.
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
