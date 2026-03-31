import subprocess
import sys
import logging
from fastmcp import FastMCP

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("hermes_mcp")

# Create the FastMCP server with name 'Hermes MCP'
mcp = FastMCP("Hermes MCP")

@mcp.tool()
def hermes_chat(query: str) -> str:
    """Run a query through the Hermes chat command-line interface.
    
    Use this tool to offload complex tasks, architectural planning, or deep research to the Hermes agent.
    
    Args:
        query: The question or instruction to send to Hermes.
    """
    try:
        # Full path to hermes as identified earlier
        hermes_path = '/home/stephen/.local/bin/hermes'
        
        logger.info(f"Running Hermes query: {query}")
        
        # Run hermes chat and capture output
        # Using -q to skip the interactive prompt and just get the answer
        result = subprocess.run(
            [hermes_path, 'chat', '-q', query],
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        error_msg = e.stderr or e.stdout or str(e)
        logger.error(f"Hermes execution failed: {error_msg}")
        return f"Error executing Hermes: {error_msg}"
    except FileNotFoundError:
        logger.error(f"Hermes CLI not found at {hermes_path}")
        return f"Error: Hermes CLI not found at {hermes_path}"
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        return f"Unexpected error: {str(e)}"

if __name__ == "__main__":
    # Check if we should run as SSE from command line args
    if "--transport" in sys.argv:
        idx = sys.argv.index("--transport")
        if idx + 1 < len(sys.argv) and sys.argv[idx+1] == "sse":
            logger.info("Starting Hermes MCP Server on SSE...")
            mcp.run(transport="sse")
        else:
            mcp.run()
    else:
        logger.info("Starting Hermes MCP Server (default transport)...")
        mcp.run()
