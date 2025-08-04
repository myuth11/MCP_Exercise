from mcp.server.fastmcp import FastMCP
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent
import os

server = FastMCP("my-python-server")

@server.tool()
def say_hello(name: str) -> str:
    """Say hello to someone"""
    return f"Hello, {name}! Welcome to MCP."

@server.tool()
def list_directory(directory_path: str) -> list:
    """List the contents of a directory"""
    try:
        files = os.listdir(directory_path)
        return files
    except FileNotFoundError:
        return "Directory not found"
    except PermissionError:
        return "Permission denied"

if __name__ == "__main__":
    print("Starting MCP server...")
    server.run(transport="stdio")
