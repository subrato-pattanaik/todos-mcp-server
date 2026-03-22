# MCP

MCP is a standard way for llms to interact with external tools and data.

# MCP architecture

It follows client-host-server architecture.

- MCP Hosts: Programs like Claude Desktop, IDEs, or your python application that want to access data through MCP
- MCP Clients: Protocol clients that maintain 1:1 connections with servers
- MCP Servers: Lightweight programs that each expose specific capabilities through the standardized Model Context Protocol (tools, resources, prompts)
- Local Data Sources: Your computer's files, databases, and services that MCP servers can securely access
- Remote Services: External systems available over the internet (e.g., through APIs) that MCP servers can connect to.

```mermaid
---
config:
  theme: neutral
  look: classic
  layout: dagre
---
flowchart LR
 subgraph Computer["Your Computer"]
        Client["Host with MCP Client<br>(Claude, IDEs, Tools)"]
        ServerA["MCP Server A"]
        ServerB["MCP Server B"]
        ServerC["MCP Server C"]
        DataA[("Local<br>Data Source A")]
        DataB[("Local<br>Data Source B")]
  end
 subgraph Internet["Internet"]
        RemoteC[("Remote<br>Service C")]
  end
    Client -- MCP Protocol --> ServerA & ServerB & ServerC
    ServerA <--> DataA
    ServerB <--> DataB
    ServerC -- Web APIs --> RemoteC
```

MCP defines three core primitives that servers can implement:

1. [Tools](https://modelcontextprotocol.io/docs/concepts/tools#python): Model-controlled functions that LLMs can invoke (like API calls, computations)
2. [Resources](https://modelcontextprotocol.io/docs/concepts/resources#python): Application-controlled data that provides context (like file contents, database records)
3. [Prompts](https://modelcontextprotocol.io/docs/concepts/prompts#python): User-controlled templates for LLM interactions

For Python developers, the most immediately useful primitive is **tools**, which allow LLMs to perform actions programmatically.

### Transport Mechanisms Deep Dive

MCP combines **wire transports** (how bytes move) with a **JSON-RPC 2.0 message layer** on HTTP-based options:

**Wire transports**

1. **Stdio (Standard IO)**:
   - Communication occurs over standard input/output streams
   - Best for local integrations when the server and client are on the same machine
   - Simple setup with no network configuration required

2. **SSE (Server-Sent Events)**:
   - Uses HTTP for client-to-server communication and SSE for server-to-client
   - Suitable for remote connections across networks
   - Allows for distributed architectures

3. **Streamable HTTP**:
   - Modern HTTP-based streaming transport that supersedes SSE for new deployments
   - Uses a unified endpoint for bidirectional communication
   - **Recommended for production deployments** due to better performance and scalability
   - Supports both stateful and stateless operation modes

**Message format on HTTP (applies to SSE and Streamable HTTP)**

4. **JSON-RPC 2.0 over HTTP (message layer)**:
   - MCP does not send arbitrary REST-style JSON for protocol traffic. On **HTTP-based** transports (SSE and Streamable HTTP), MCP uses **JSON-RPC 2.0** messages: each message is JSON with fields such as `jsonrpc`, `id`, `method`, and `params` (for requests) or `result` / `error` (for responses).
   - That layer is how the client and server exchange protocol operations (`initialize`, `tools/list`, `tools/call`, `notifications/...`, etc.). Your **tool arguments** and **tool results** appear *inside* those JSON-RPC `params` / `result` payloads, still as JSON, but wrapped by JSON-RPC.
   - This is **not** a fourth wire transport alongside stdio, SSE, and Streamable HTTP; it is the **contract for what goes in HTTP bodies or streams** once you leave stdio. SSE and Streamable HTTP differ in *how* HTTP and streaming are used; both carry this same JSON-RPC 2.0 MCP traffic.

Understanding when to use each transport is crucial for building effective MCP implementations:

- Use **Stdio** when building single-application integrations or during development
- Use **SSE** for development or when working with older MCP implementations
- Use **Streamable HTTP** for production deployments where you need the best performance and scalability

**Note:** Only **SSE** and **Streamable HTTP** use **HTTP** as the wire transport. **Stdio** does not. **JSON-RPC 2.0** (item 4) is the **protocol message format** on those HTTP transports, not a separate transport you pick instead of SSE or Streamable HTTP.

#### Transport Mechanism Comparison

```mermaid
---
config:
  theme: neutral
  look: classic
  layout: dagre
---
flowchart LR
 subgraph Stdio["Stdio Transport"]
        Client1["MCP Client"]
        Server1["MCP Server"]
  end
 subgraph SSE["SSE Transport"]
        Client2["MCP Client"]
        Server2["MCP Server"]
  end
 subgraph StreamableHTTP["Streamable HTTP Transport"]
        Client3["MCP Client"]
        Server3["MCP Server"]
  end
 subgraph Local["Local Deployment"]
        Stdio
  end
 subgraph Remote["Remote Deployment"]
        SSE
        StreamableHTTP
  end
    Client1 -- stdin/stdout<br>(bidirectional) --> Server1
    Client2 -- HTTP POST<br>(client to server) --> Server2
    Server2 -- SSE<br>(server to client) --> Client2
    Client3 -- Unified HTTP<br>(bidirectional streaming) --> Server3
    style Client1 fill:#BBDEFB
    style Server1 fill:#BBDEFB
    style Client2 fill:#BBDEFB
    style Server2 fill:#E1BEE7
    style Client3 fill:#C8E6C9
    style Server3 fill:#C8E6C9
```

#### JSON vs JSON-RPC (quick contrast)

- **Typical HTTP APIs** often use JSON bodies with **ad hoc** shapes (REST resources, custom error objects, etc.).
- **MCP over HTTP** still uses JSON, but **protocol** messages follow **JSON-RPC 2.0** so clients and servers agree on methods, IDs, and errors. Same idea—HTTP carrying JSON—with a **stricter envelope** for MCP traffic.
