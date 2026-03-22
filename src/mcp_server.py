"""Todos MCP server"""

from fastmcp import FastMCP
from tools.todos.todos import register_todos_tools

mcp = FastMCP(
    name="todos-mcp-server",
    instructions="This is a MCP server for managing todos",
    version="0.1.0",
    auth=None,
    middleware=None,
    providers=None,
    transforms=None,
)

register_todos_tools(mcp)

# this will run if we use "uv run python src/mcp_server.py"
# In that case FastMCP loads the module, takes the mcp object, and runs the server itself. Code under __main__ never runs.
if __name__ == "__main__":
    print("Running MCP server on HTTP transport...")
    mcp.run(transport="http", port=8080)
