import asyncio

from sciverse import AgentToolsClient


async def main() -> None:
    async with AgentToolsClient() as client:
        response = await client._client.get(
            "/meta-catalog",
            params={"include_sample_values": "false"},
        )
        response.raise_for_status()

    selected = {
        key: value
        for key, value in response.headers.items()
        if any(term in key.lower() for term in ("limit", "quota", "remaining", "reset"))
    }
    if selected:
        for key, value in sorted(selected.items()):
            print(f"{key}: {value}")
    else:
        print("NO_QUOTA_HEADERS")


asyncio.run(main())
