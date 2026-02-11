import asyncio
import json
from pprint import pprint
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.types import TextContent

def section(title: str):
    print("\n" + "=" * 60)
    print(f"{title}")
    print("=" * 60)


async def main():
    server = StdioServerParameters(
        command="./.venv/bin/python",
        args=["main.py"],
    )

    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:

            section("INITIALIZING MCP SESSION")
            await session.initialize()
            print("✓ Session initialized")

            section("LISTING TOOLS")
            tools = await session.list_tools()
            pprint(tools)

            section("CALLING TOOL: get_docs")
            result = await session.call_tool(
                "get_docs",
                {
                    "query": "vector stores",
                    "library": "langchain"
                }
            )

            section("RAW TOOL RESULT")
            pprint(result)

            if result.content:
                
                section("EXTRACTED TEXT CONTENT")

                if result.content:
                    for item in result.content:
                        if isinstance(item, TextContent):
                            print(item.text[:1000])
                        else:
                            print(f"[Non-text content type: {type(item).__name__}]")

asyncio.run(main())
