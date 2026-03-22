"""Tools for managing todos"""

from fastmcp import FastMCP
from tools.helper import safe_request
from constants import TODOS_SERVER_API_URL


def register_todos_tools(mcp: FastMCP) -> None:
    """Register todos tools with the MCP server"""

    # Get all todos tool
    @mcp.tool
    async def get_todos() -> list[dict]:
        """Get all todos"""
        todos = await safe_request("GET", f"{TODOS_SERVER_API_URL}/todos/")
        return todos

    @mcp.tool
    async def create_todo(
        title: str, description: str, completed: bool = False
    ) -> dict:
        """Create a new todo."""
        return await safe_request(
            "POST",
            f"{TODOS_SERVER_API_URL}/todos/",
            json={
                "title": title,
                "description": description,
                "completed": completed,
            },
        )

    @mcp.tool
    async def update_todo(
        todo_id: int,
        title: str,
        description: str,
        completed: bool,
    ) -> dict:
        """Replace a todo (full update, PUT)."""
        return await safe_request(
            "PUT",
            f"{TODOS_SERVER_API_URL}/todos/{todo_id}",
            json={
                "title": title,
                "description": description,
                "completed": completed,
            },
        )

    @mcp.tool
    async def patch_todos(
        todo_id: int,
        title: str | None = None,
        description: str | None = None,
        completed: bool | None = None,
    ) -> dict:
        """Partially update a todo (PATCH). Only provided fields are sent."""
        body: dict = {}
        if title is not None:
            body["title"] = title
        if description is not None:
            body["description"] = description
        if completed is not None:
            body["completed"] = completed
        if not body:
            raise ValueError("Provide at least one of: title, description, completed")
        return await safe_request(
            "PATCH", f"{TODOS_SERVER_API_URL}/todos/{todo_id}", json=body
        )

    @mcp.tool
    async def delete_todo(todo_id: int) -> dict | None:
        """Delete a todo by id."""
        return await safe_request("DELETE", f"{TODOS_SERVER_API_URL}/todos/{todo_id}")
