"""MCP server that exposes the window's colour functions as tools.

Claude Code starts this file itself and talks to it over stdin/stdout, so
never print() here: it would corrupt the protocol.
"""

import socket

from mcp.server.mcpserver import MCPServer

HOST, PORT = "127.0.0.1", 8765  # must match app.py

mcp = MCPServer("colour-window")


def send(command: str) -> str:
    """Send a command to the running window and return its reply."""
    try:
        with socket.create_connection((HOST, PORT), timeout=3) as connection:
            connection.sendall(command.encode())
            return connection.recv(1024).decode()
    except OSError:
        return "Could not reach the window. Start it with: uv run app.py"


# The function name, type hints and docstring are all Claude sees of a tool.

@mcp.tool()
def set_ocean() -> str:
    """Change the window background to ocean blue."""
    return send("ocean")


@mcp.tool()
def set_forest() -> str:
    """Change the window background to forest green."""
    return send("forest")


@mcp.tool()
def set_sunset() -> str:
    """Change the window background to sunset orange."""
    return send("sunset")


@mcp.tool()
def set_midnight() -> str:
    """Change the window background to midnight, a very dark blue."""
    return send("midnight")


if __name__ == "__main__":
    mcp.run()  # stdio by default
