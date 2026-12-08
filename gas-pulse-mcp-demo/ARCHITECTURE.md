# Architecture

```mermaid
flowchart LR
    C[MCP client] -->|initialize, list, call| S[Python MCP SDK over stdio]
    S --> T[Read-only observation tool]
    T --> F[Synthetic observation]
    F --> G[Freshness and schema checks]
    G --> R[Structured result or tool error]
```

The MCP SDK owns session lifecycle, capability discovery and transport framing. The application owns the supported chain, freshness window and schema. The only data source is a local fixture with an age of two seconds. The observation code separates block time from collection time and keeps fee units exact.

The tool advertises read-only and closed-world hints. The code enforces that boundary through its lack of network adapters, arbitrary RPC methods and signing interfaces. Stale or future-dated observations become explicit errors. Consumers can branch on the MCP error flag rather than guessing from a text response.

The tests run a real SDK session in memory for discovery and tool calls. Direct checks exercise stale and future timestamps. The bundled demo exercises subprocess stdio through the same SDK. Protocol reference [MCP transports](https://modelcontextprotocol.io/specification/2025-06-18/basic/transports).
