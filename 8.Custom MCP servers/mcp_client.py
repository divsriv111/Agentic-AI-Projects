# User -> AI Agent -> MCP Client (ask tools list) -> MCP Server (returns tools list)
# MCP Client (passes the list) -> AI Agent (decides and calls the execute tool via client)
# so, AI Agent (decision maker) <-> MCP Client (only mediation layer) <-> MCP server (has tool definitions and executes them)
from fastmcp import Client
from pathlib import Path


async def connect():
    """
    Connect to the MCP Server.
    """

    # can be complete path, url, etc
    client = Client(Path(__file__).with_name("mcp_server.py"))
    await client.__aenter__()  # connects to the server
    print("Connected to MCP Server.")
    return client


async def disconnect(client):
    """
    Close the MCP connection.
    """

    # closes the connection
    await client.__aexit__(
        None,
        None,
        None
    )


async def discover_tools(client):
    """
    Retrieve all tools from the server.
    """

    tools = await client.list_tools()
    return tools


async def execute_tool(
    client,
    tool_name,
    arguments=None
):
    """
    Execute a tool.
    """

    if arguments is None:
        arguments = {}

    result = await client.call_tool(
        tool_name,
        arguments
    )

    return result
