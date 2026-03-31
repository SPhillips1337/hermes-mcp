# Patterns & Lessons Learned

## Successes

- **FastMCP Integration**: Setting up the server with `FastMCP` was quick and efficient.
- **`uv` for Dependency Management**: `uv sync` and `uv run` proved to be robust and high-velocity.
- **Subprocess Bridge**: The `hermes chat -q` subprocess bridge is a reliable way to connect to the external CLI.

## Failures & Gotchas

- **Path Hardcoding**: The location of the `hermes` CLI was initially hardcoded as `/home/stephen/.local/bin/hermes`.
    - **Lesson**: It's important to be mindful of user-specific paths and consider making these configurable.

## Distilled Wisdom

- **Reproducibility**: Always commit `uv.lock` for applications to ensure consistent environments across machines.
- **Documentation**: Keep the `README.md` updated with the latest repository URLs and configuration details.
- **LTM Integration**: Building for AI-agent intelligence from day one is easier than retrofitting it.
