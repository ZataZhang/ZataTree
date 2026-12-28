import asyncio
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters


async def main():
    target = StdioServerParameters(
        command=sys.executable,
        args=[str(Path(__file__).with_name("server.py"))],
    )
    async with Client(target) as client:
        print(client.protocol_version)
        print([t.name for t in (await client.list_tools()).tools])
        prompt = await client.get_prompt("review", {"version": "1.8.0"})
        print(prompt.messages[0].content.text)
        doc = await client.read_resource("docs://release/rules")
        print(doc.contents[0].text)
        for version in ("1.8.0", "1.8.1", "9.9.9"):
            result = await client.call_tool("list_blockers", {"version": version})
            if result.is_error:
                print(version, "查询失败，无法判断")
            else:
                print(version, result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
