# Agent Intelligence Protocol

This project is optimized for autonomous AI agents using the **Antigravity Agents Prompt Protocol**. It leverages Long-Term Memory (LTM) to maintain architectural context and development momentum.

## 🧠 Long-Term Memory (LTM)

Persistent context is stored in the `.antigravity/memories/` directory. Agents should read these files to understand the "Why" behind the "How".

| Component | Purpose |
| --- | --- |
| `codebase_insights/` | Summaries of complex modules and logic. |
| `architectural_decisions/` | Records of design choices and tradeoffs. |
| `patterns_and_lessons.md` | Logs of successes, failures, and distilled wisdom. |

## 🚀 Agent Directives

1.  **Consult Memory First**: Before proposing major changes, review `architectural_decisions/` to understand existing constraints.
2.  **Update Memory Often**: Upon completing a task, update `patterns_and_lessons.md` with any new insights.
3.  **Autonomous Verification**: Use the `BOOTSTRAP.md` workflow to verify system integrity after changes.

## 🚦 Tool Usage

- **FastMCP**: This server uses the FastMCP framework. Refer to `codebase_insights/mcp_server.md` for implementation details.
- **Hermes CLI**: Interaction with the Hermes Agent is done via a subprocess bridge.
