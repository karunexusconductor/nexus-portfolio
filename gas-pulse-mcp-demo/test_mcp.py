# SPDX-License-Identifier: MIT
"""Run a real MCP session against both successful and rejected inputs."""
import asyncio
import unittest
from datetime import datetime, timedelta, timezone

from mcp import Client
from server import observation, server


class GasPulseTests(unittest.TestCase):
    def test_future_and_stale_inputs(self):
        now = datetime.now(timezone.utc)
        for block_time in (now - timedelta(seconds=21), now + timedelta(seconds=1)):
            with self.subTest(block_time=block_time), self.assertRaisesRegex(ValueError, "freshness"):
                observation(block_time, now, 20)

    def test_mcp_tool_contract(self):
        async def exercise():
            async with Client(server) as session:
                tools = await session.list_tools()
                self.assertEqual([tool.name for tool in tools.tools], ["get_gas_observation"])
                self.assertTrue(tools.tools[0].annotations.read_only_hint)
                result = await session.call_tool("get_gas_observation", {})
                self.assertFalse(result.is_error)
                self.assertEqual(result.structured_content["source"], "synthetic_fixture")
                self.assertEqual(result.structured_content["base_fee_wei_per_gas"], "200000000")
                for invalid in ({"chain": "other"}, {"max_age_seconds": 1}):
                    with self.subTest(invalid=invalid):
                        rejected = await session.call_tool("get_gas_observation", invalid)
                        self.assertTrue(rejected.is_error)
                        if "max_age_seconds" in invalid:
                            self.assertIn("freshness", rejected.content[0].text)

        asyncio.run(exercise())
