# MCP Server Insights

The `hermes-mcp` project provides a Model Context Protocol (MCP) server implemented using the `FastMCP` framework in Python.

## Core Components

- **`src/server.py`**: The entry point for the server. It initializes the `FastMCP` instance and registers the `hermes_chat` tool.
- **`hermes_chat` Tool**: A wrapper around the `hermes` command-line interface. It uses `subprocess.run` to execute `hermes chat -q <query>` and captures the output.

## Dependencies

- **`fastmcp`**: High-performance MCP framework.
- **`subprocess`**: Used to communicate with the external `hermes` CLI.

## Tool Mechanics

The `hermes_chat` tool is designed for offloading:
- Complex tasks
- Architectural planning
- Deep research

The query is passed directly to the CLI, and the result is returned as a string. Error handling is in place for `CalledProcessError`, `FileNotFoundError`, and general exceptions.
