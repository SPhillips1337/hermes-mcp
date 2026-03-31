# Architectural Decision: Choice of MCP Framework

**Decision**: Using `FastMCP` (Python) for the Hermes MCP server implementation.

## Context

The `hermes-mcp` project aims to bridge the gap between AI tools and the `hermes` CLI. Python's `FastMCP` was selected for its simplicity and robustness.

## Considered Alternatives

- **Node.js (MCP SDK)**: While well-supported, Python was preferred for its strong presence in the AI and LLM toolchain.
- **Bespoke MCP implementation**: Using the raw MCP protocol was considered but discarded in favor of a higher-level framework.

## Tradeoffs

- **Pros**:
    - High-velocity development using a high-level SDK.
    - Excellent integration with existing Python-based AI workflows.
    - Native support for `uv` for dependency management.
- **Cons**:
    - Reliance on an external library (`fastmcp`) which is still evolving.

## Rationale

`FastMCP` allows for clean definition of tools and resources while handling the underlying JSON-RPC communication efficiently. The subprocess bridge for the `hermes` CLI is straightforward in Python, making it the most pragmatic choice.
