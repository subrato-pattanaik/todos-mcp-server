from fastmcp import FastMCP
import uuid

mcp = FastMCP("todos-mcp-server")


@mcp.tool
def get_todos():
    return [
        {"id": 1, "title": "Buy groceries", "completed": False},
        {"id": 2, "title": "Finish report", "completed": True},
    ]


@mcp.tool
def add_todo(title: str):
    todo_id = str(uuid.uuid4())
    return {"success": True, "id": todo_id, "title": title, "completed": False}


@mcp.tool
def update_todo(id: int, title: str, completed: bool):
    return {"id": id, "title": title, "completed": completed}


@mcp.tool
def delete_todo(id: int):
    return {"id": id}


if __name__ == "__main__":
    print("Running MCP server on stdio transport...")
    mcp.run(transport="stdio")
