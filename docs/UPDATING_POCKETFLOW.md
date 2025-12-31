# Updating PocketFlow

This library vendors [PocketFlow](https://github.com/The-Pocket/PocketFlow) using `git subtree` to provide the execution engine graph.

## To Pull Updates

To pull the latest changes from the PocketFlow `main` branch:

```bash
# Ensure the remote is added (run once)
# git remote add -f pocketflow https://github.com/The-Pocket/PocketFlow.git

# Pull updates (squashing commits)
git subtree pull --prefix src/sagethinking/vendors/pocketflow pocketflow main --squash
```

## Structure

PocketFlow is located at `src/sagethinking/vendors/pocketflow`.
This means usage within the library should be:

```python
from sagethinking.pocketflow import Node, Flow
```

