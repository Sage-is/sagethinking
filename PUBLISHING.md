# Publishing Guide

This guide describes how to publish new versions of `sagethinking`.

## Prerequisites

1.  **PyPI Account**: You need an account on [PyPI](https://pypi.org/).
2.  **API Token**: Generate an API token on PyPI with "Scope" set to "Entire account" (for the first publish) or this specific project.
3.  **Authentication**: `uv` will look for your token. You can set it via environment variable:
    ```bash
    export UV_PUBLISH_TOKEN=pypi-YOUR_TOKEN_HERE
    ```

## Publishing Steps

### 1. Update Version
Edit `pyproject.toml` and increment the `version` number.
```toml
[project]
version = "0.1.1"  # Increment this
```

### 2. Build
Run the build command via Make:
```bash
make build
```
This will create distribution files in the `dist/` directory.

### 3. Verify
Check the `dist/` folder content. You should see a `.whl` and a `.tar.gz` file.

### 4. Publish
Run the publish command:
```bash
make publish
```

## Using TestPyPI (Optional but Recommended)

For testing releases without affecting the main index:

```bash
uv publish --publish-url https://test.pypi.org/legacy/
```
(You will need a separate account and token for TestPyPI).
