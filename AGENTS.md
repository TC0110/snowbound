# Editing the public release page

This repository publishes the Snowbound release page. The Unreal project and distributable belong to separate workflows. Work from the public revision in an isolated checkout.

Before editing, identify the reader action that must still work, such as getting to the Windows download or finding a screenshot. Run `python -B tools/verify.py` with Python 3.9+ from the root. The check covers the release page's inline link format, canonical download and jam destinations, screenshot navigation and local file targets. For a destination change, also inspect the live landing page before sign-off. The verifier runs offline.

For significant changes, request fresh read-only review of the diff and acceptance evidence. An independent writer needs its own worktree. See the [worker setup and GitHub activation steps](docs/development-isolation.md).
