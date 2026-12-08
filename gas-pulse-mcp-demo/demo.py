# SPDX-License-Identifier: MIT
"""Exercise the same MCP methods a host uses, without a UI."""
import argparse
import asyncio
import json
from pathlib import Path
import sys

from mcp import Client, StdioServerParameters


async def demo(max_age_seconds: int) -> int:
    command = StdioServerParameters(
        command=sys.executable,
        args=[str(Path(__file__).with_name("server.py"))],
    )
    async with asyncio.timeout(15), Client(command) as client:
        tools = await client.list_tools()
        if not any(tool.name == "get_gas_observation" for tool in tools.tools):
            raise RuntimeError("Gas observation tool was not advertised")
        result = await client.call_tool(
            "get_gas_observation", {"chain": "base", "max_age_seconds": max_age_seconds}
        )
        if result.is_error:
            print(result.content[0].text, file=sys.stderr)
            return 1
        print(json.dumps(result.structured_content, indent=2))
        return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-age-seconds", type=int, default=20)
    raise SystemExit(asyncio.run(demo(parser.parse_args().max_age_seconds)))
