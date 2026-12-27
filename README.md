# mcp-initial-tests


![02.png](docs/02.png)
A window with a coloured background that Claude can change through MCP.

    Claude Code <--stdin/stdout--> mcp_server.py <--port 8765--> app.py (window)

1. Start the window: `uv run app.py`
2. Start `claude` in this folder and approve the `colour-window` server
   (it is registered in `.mcp.json`). Check it with `/mcp`.
3. Ask: "make the window sunset"

To add a colour, write a function in `app.py`, add it to `COMMANDS`, add a
matching tool in `mcp_server.py`, then restart the app and reconnect via `/mcp`.
