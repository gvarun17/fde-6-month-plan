# Week 10 · Day 5 (Friday) — Expose your tools with MCP

**Goal:** Build an MCP server and test it with the Inspector.

> 💲 **Cost warning:** Free. The MCP Inspector needs Node.js (free) from https://nodejs.org.

## Steps

1. `pip install "mcp[cli]"` (this course uses MCP Python SDK version 2; `mcp version` shows it).

2. Create `brightline_mcp.py`:
   ```python
   from mcp.server.mcpserver import MCPServer
   from tools import get_order as _get_order, search_policy as _search

   mcp = MCPServer("brightline")

   @mcp.tool()
   def get_order(order_id: int) -> dict:
       """Get status, dates, ship mode and total of one Brightline order."""
       return _get_order(order_id)

   @mcp.tool()
   def search_policy(query: str) -> list[dict]:
       """Search Brightline policy documents. Returns chunks with their source file."""
       return _search(query)

   if __name__ == "__main__":
       mcp.run()
   ```

3. Run the Inspector: `mcp dev brightline_mcp.py` (or `npx @modelcontextprotocol/inspector python brightline_mcp.py`). Open the URL it prints.

4. In the Inspector: List tools → call `get_order` with 42 → call `search_policy` with "warranty phone".

5. (Optional) Add the server to an MCP client such as Claude Desktop with its JSON config, and ask about order 42.

## Check that it works

```bash
mcp dev brightline_mcp.py   # then use the Inspector UI
```

**Expected result:** The Inspector lists 2 tools with schemas, and both calls return data.

**Done when:** Your tools work through MCP without any change to the tool code.

[← Back to week 10](../README.md)
