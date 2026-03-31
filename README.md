# Hermes MCP

Hermes MCP is a Model Context Protocol (MCP) server that acts as a bridge for the **Hermes Agent**. It enables AI tools, autonomous agents, and IDEs (like Claude Desktop) to leverage Hermes as a powerful sub-agent for offloading complex tasks, performing deep research, or architectural planning.

For more information about the **Hermes Agent**, visit the official website: [https://hermes-agent.nousresearch.com/](https://hermes-agent.nousresearch.com/).

## 🚀 Overview

The Hermes MCP server exposes the core capabilities of the Hermes Agent through the standard Model Context Protocol. By connecting this server to your preferred AI environment, you can delegate work to Hermes seamlessly.

- **Sub-Agent Delegation**: Treat Hermes as a specialized collaborator within your existing workflow.
- **Deep Research & Planning**: Use Hermes's advanced reasoning for tasks that require more than a single-turn LLM response.
- **FastMCP Integration**: Built on top of the high-performance `fastmcp` framework for Python.

## 🛠 Features

### Tools

- **`hermes_chat`**: The primary tool for interacting with the Hermes Agent.
    - **Usage**: Send a query or instruction (e.g., "Analyze the security of this project" or "Plan a migration to a distributed architecture").
    - **Mechanism**: Executes the `hermes chat` command-line interface in non-interactive mode and returns the distilled output.

## 📦 Installation

This project uses `uv` for lightning-fast Python dependency management.

1. **Clone the repository**:
   ```bash
   git clone https://github.com/SPhillips1337/hermes-mcp.git
   cd hermes-mcp
   ```

2. **Sync dependencies**:
   ```bash
   uv sync
   ```

## ⚙️ Configuration

The server currently expects the Hermes CLI to be installed at `/home/user/.local/bin/hermes`. 

### Claude Desktop Configuration

To use Hermes MCP with Claude Desktop, add the following to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "hermes": {
      "command": "uv",
      "args": [
        "--directory",
        "/home/user/hermes-mcp",
        "run",
        "hermes-mcp"
      ]
    }
  }
}
```

## 🤖 Agent Intelligence & LTM

This project is optimized for autonomous AI agents using the **Antigravity Agents Prompt Protocol**. 

- **Long-Term Memory (LTM)**: Persistent context, architectural decisions, and lessons learned are stored in the `.antigravity/memories/` directory.
- **Agent Protocol**: See [AGENTS.md](file:///home/user/hermes-mcp/AGENTS.md) for the development protocol and agent directives.
- **Bootstrapping**: Use the workflow in [BOOTSTRAP.md](file:///home/user/hermes-mcp/BOOTSTRAP.md) to initialize and verify the project's memory.

## 🧑‍💻 Development

### Running the server locally

You can run the server in development mode using `uv`:

```bash
uv run src/server.py
```

### Testing the Tool

If you have the server running, you can test the `hermes_chat` tool directly if your MCP client supports tool inspection/execution.

## 📄 License

MIT