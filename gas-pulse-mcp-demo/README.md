# Gas Pulse MCP demo

[![mcptry](https://mcptry.com/badge/com.nexusconductor/gas-pulse)](https://mcptry.com/servers/com.nexusconductor/gas-pulse)

The live hosted Gas Pulse connector is `https://gas-pulse.nexusconductor.com/mcp` (official MCP Registry: `com.nexusconductor/gas-pulse`); the badge shows its independent live status.

A small Python MCP server that returns a structured, read-only Base gas observation. Use it to learn how a client discovers a tool, validates inputs and handles stale data. The server uses a synthetic fixture and makes no network calls.

## Quickstart

Requires Python 3.11 or newer.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python demo.py
.venv/bin/python -m unittest -v
```

The demo client starts the server over stdio, initializes an MCP session, lists tools and calls `get_gas_observation`. Expect `chain: "base"`, `source: "synthetic_fixture"` and `base_fee_wei_per_gas: "200000000"`. Timestamps vary by run. The fee is a string in wei per gas. It represents a synthetic base fee per gas, not the total cost of a transaction.

### Reproduce a stale-data error

```sh
.venv/bin/python demo.py --max-age-seconds 1
```

The synthetic block is two seconds old. The tool rejects it for the requested one-second window. The client prints the tool error to stderr and exits with status 1.

### Connect an MCP host

Use a host that supports local stdio servers. In hosts that use an `mcpServers` configuration, set the executable and script paths to the absolute paths on your machine.

```json
{
  "mcpServers": {
    "gas-pulse-demo": {
      "command": "/absolute/path/to/gas-pulse-mcp-demo/.venv/bin/python",
      "args": ["/absolute/path/to/gas-pulse-mcp-demo/server.py"]
    }
  }
}
```

Run the demo client first if the host cannot find the tool. If the demo succeeds, check that the host uses the same virtual environment and absolute paths, then reload its configuration. Match the JSON layout to your host's documentation.

## Maturity

This is a local educational sample inspired by the Gas Pulse observation connector. It demonstrates tool discovery, structured output, strict chain selection and freshness handling. It uses a fixed fee and block number, has no live RPC adapter, and cannot sign transactions or settle payments. See [architecture](ARCHITECTURE.md).
