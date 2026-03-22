.PHONY: install dev start lint format test type dev_inspector start_inspector

install:
	uv sync

dev:
	uv run fastmcp run src/mcp_server.py:mcp --transport http --port 8080 --reload

start:
	uv run fastmcp run src/mcp_server.py:mcp --transport http --port 8080

format:
	uv run ruff format src/ tests/

test: 
	uv run ruff check src/ tests/

type:
	uv run ty check src/ tests/

lint: 
	uv run ruff check src/ tests/

dev_inspector: 
	uv run fastmcp dev inspector src/mcp_server.py --reload

start_inspector:
	uv run fastmcp dev inspector src/mcp_server.py 