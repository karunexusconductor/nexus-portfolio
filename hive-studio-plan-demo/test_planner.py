# SPDX-License-Identifier: MIT
import unittest

from planner import Timeline, apply_plan, parse_plan


class PlannerTests(unittest.TestCase):
    def setUp(self):
        self.current = Timeline(1, ("intro",))
        self.library = frozenset({"outro"})

    def test_review_and_apply_once(self):
        plan = parse_plan('{"revision": 1, "append": ["outro"]}', self.current, self.library)
        with self.assertRaisesRegex(ValueError, "approval"):
            apply_plan(self.current, plan, approved=False)
        latest = apply_plan(self.current, plan, approved=True)
        self.assertEqual(latest, Timeline(2, ("intro", "outro")))
        with self.assertRaisesRegex(ValueError, "Stale"):
            apply_plan(latest, plan, approved=True)

    def test_rejects_invalid_or_unavailable_commands(self):
        cases = (
            '{"revision": true, "append": ["outro"]}',
            '{"revision": 1, "append": ["unknown"]}',
            '{"revision": 1, "append": ["outro"], "op": "delete"}',
        )
        for data in cases:
            with self.subTest(data=data), self.assertRaises(ValueError):
                parse_plan(data, self.current, self.library)
