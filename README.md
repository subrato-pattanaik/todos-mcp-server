# Todos MCP Server

Simple todos mcp server that use todos-service as a backend service.

It contains mcp tools for todos to interact with todos-service.

It uses streamalbe-http transport for mcp server.

## Tech stack

- Python 3.14
- Fastmcp - a nice way (framework) to build mcp servers
- Httpx - a client to interact with todos-service

## How to run this application

1. Clone the repo

```bash
git clone <repo-url>
```

2. Cd into the directory

```bash
cd todos-mcp-server
```

3. Install deps

```bash
uv sync
```

4. Run the mcp server using uv with hot reload

```bash
make dev
```

5. Inspect mcp

```bash
make dev_inspector
```
