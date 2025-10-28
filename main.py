from fastmcp import FastMCP
import typing as t

# Create the MCP server instance
mcp = FastMCP(name="Calculator Server")

# Define a tool: A function the LLM can call
@mcp.tool
def add(a: int, b: int) -> int:
    """Adds two integers together."""
    return a + b

# Define a resource: Read-only data exposed via a URI
@mcp.resource("resource://config")
def get_config() -> dict:
    """Returns the server's configuration."""
    return {
        "version": "1.0",
        "description": "A simple calculator MCP server",
        "supported_operations": ["addition"]
    }

if __name__ == "__main__":
    mcp.run(transport="stdio")  # Runs via stdio for local testing; use "sse" for streaming