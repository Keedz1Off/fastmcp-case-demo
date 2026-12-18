import asyncio

from fastmcp import Client, FastMCP
from fastmcp.exceptions import ToolError
from fastmcp.server.middleware import Middleware


class ReadPermission(Middleware):
    def __init__(self, can_read: bool):
        self.can_read = can_read

    async def on_call_tool(self, context, call_next):
        if not self.can_read:
            raise ToolError("Read permission required")
        return await call_next(context)


def make_server(*, can_read: bool):
    server = FastMCP("Notes demo")
    server.add_middleware(ReadPermission(can_read))
    calls = []

    @server.tool
    def read_note() -> str:
        """Return a sample note."""
        calls.append("read_note")
        return "Demo note"

    return server, calls


async def show_call(label, *, can_read):
    server, calls = make_server(can_read=can_read)
    async with Client(server) as client:
        try:
            async with asyncio.timeout(2):
                result = await client.call_tool("read_note")
            outcome = result.data
        except ToolError as error:
            outcome = f"Error ({error})"

    print(f"{label}: {outcome} | tool calls: {len(calls)}")


async def main():
    await show_call("Reader", can_read=True)
    await show_call("Guest", can_read=False)


if __name__ == "__main__":
    asyncio.run(main())
