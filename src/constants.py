"""Constants for the todos MCP server"""

import os

# Default matches local Todo API; override with TODOS_SERVER_API_URL. Must include http:// or https://
TODOS_SERVER_API_URL = (
    os.getenv("TODOS_SERVER_API_URL") or "http://localhost:8000"
).rstrip("/")
