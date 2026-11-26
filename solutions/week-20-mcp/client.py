"""Call a remote MCP server over Streamable HTTP (MCP Python SDK v2)."""
import asyncio

from mcp.client.client import Client


async def main():
    async with Client("http://127.0.0.1:8765/mcp") as c:
        tools = await c.list_tools()
        print("tools:", [t.name for t in tools.tools])
        r = await c.call_tool("get_order", {"order_id": 42})
        print("call:", r.content[0].text)
        res = await c.read_resource("policy://returns")
        print("resource:", res.contents[0].text[:30])
        p = await c.get_prompt("support_reply", {"question": "Can I return a desk?"})
        print("prompt messages:", len(p.messages))

asyncio.run(main())
