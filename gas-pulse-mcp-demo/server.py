# SPDX-License-Identifier: MIT
"""Read-only MCP sample with a deterministic, synthetic observation."""
from datetime import datetime, timedelta, timezone
from typing import Literal

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations
from pydantic import BaseModel, ConfigDict

server = MCPServer("Gas Pulse Demo", version="0.1.0")


class Observation(BaseModel):
    model_config = ConfigDict(extra="forbid")

    chain: Literal["base"]
    source: Literal["synthetic_fixture"]
    block_number: int
    block_time: datetime
    observed_at: datetime
    age_seconds: int
    base_fee_wei_per_gas: str


def observation(block_time: datetime, now: datetime, max_age_seconds: int) -> Observation:
    if not 1 <= max_age_seconds <= 60:
        raise ValueError("max_age_seconds must be between 1 and 60")
    age = (now - block_time).total_seconds()
    if age < 0 or age > max_age_seconds:
        raise ValueError("Observation is outside the allowed freshness window")
    return Observation(
        chain="base",
        source="synthetic_fixture",
        block_number=100,
        block_time=block_time,
        observed_at=now,
        age_seconds=int(age),
        base_fee_wei_per_gas="200000000",
    )


@server.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=False))
async def get_gas_observation(
    chain: Literal["base"] = "base", max_age_seconds: int = 20
) -> Observation:
    """Return one synthetic Base base-fee observation, or reject a stale fixture."""
    now = datetime.now(timezone.utc)
    try:
        return observation(now - timedelta(seconds=2), now, max_age_seconds)
    except ValueError as error:
        raise ToolError(str(error)) from error


if __name__ == "__main__":
    server.run()
