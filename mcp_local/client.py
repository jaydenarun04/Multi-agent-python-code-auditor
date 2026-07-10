import asyncio
import json

from mcp import ClientSession
from mcp.client.stdio import stdio_client, StdioServerParameters


async def call_tool(tool_name: str, arguments: dict):
    server = StdioServerParameters(
        command="python",
        args=["-m", "mcp_local.server"],
    )

    async with stdio_client(server) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:

            await session.initialize()

            result = await session.call_tool(
                tool_name,
                arguments,
            )

            # Convert CallToolResult into plain text
            if result.content:
                text = result.content[0].text

                # Validate JSON and return a JSON string
                try:
                    parsed = json.loads(text)
                    return json.dumps(parsed)
                except Exception:
                    return json.dumps({
                        "response": text
                    })

            return json.dumps({
                "error": "No response received from MCP tool."
            })


def run_tool(tool_name: str, arguments: dict):
    return asyncio.run(call_tool(tool_name, arguments))