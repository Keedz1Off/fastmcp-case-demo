import asyncio
from unittest import IsolatedAsyncioTestCase

from fastmcp import Client
from fastmcp.exceptions import ToolError

from demo import make_server


class NotePermissionTests(IsolatedAsyncioTestCase):
    async def test_reader_receives_note_and_tool_runs_once(self):
        server, calls = make_server(can_read=True)

        async with Client(server) as client:
            async with asyncio.timeout(2):
                result = await client.call_tool("read_note")

        self.assertEqual(result.data, "Demo note")
        self.assertEqual(calls, ["read_note"])

    async def test_guest_receives_permission_error_and_tool_does_not_run(self):
        server, calls = make_server(can_read=False)

        async with Client(server) as client:
            with self.assertRaisesRegex(ToolError, "Read permission required"):
                async with asyncio.timeout(2):
                    await client.call_tool("read_note")

        self.assertEqual(calls, [])
