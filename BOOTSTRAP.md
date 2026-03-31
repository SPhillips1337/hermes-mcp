# LTM Bootstrapping Workflow

This workflow initializes and verifies the Long-Term Memory (LTM) system for the `hermes-mcp` project.

## Initialization

1. Create the base memory directories if they don't exist:
   ```bash
   mkdir -p .antigravity/memories/codebase_insights
   mkdir -p .antigravity/memories/architectural_decisions
   ```
2. Review the `src/server.py` implementation to understand the current toolset.
3. Update `codebase_insights/mcp_server.md` with descriptions of the available tools (`hermes_chat`).

## Verification

// turbo
1. Run the MCP server in dev mode to ensure it starts without errors:
   ```bash
   uv run src/server.py
   ```
2. Verify that the `.antigravity/` directory is present and contains non-empty memory files.

## Maintenance

- Upon any significant architectural change (e.g., adding a new tool or changing the underlying framework), update the corresponding file in `architectural_decisions/`.
- After each task completion, append any "gotchas" or best practices to `patterns_and_lessons.md`.
