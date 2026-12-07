import asyncio
import json
from pathlib import Path

from sciverse import AgentToolsClient


OUTPUT = Path(__file__).resolve().parents[1] / "data" / "raw" / "sciverse" / "meta_search_li6ps5cl.json"


async def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    async with AgentToolsClient(timeout=60.0) as client:
        response = await client.search_papers(
            query="Li6PS5Cl lithium argyrodite chlorine",
            page=1,
            page_size=100,
            freshness_boost="NONE",
        )
    OUTPUT.write_text(
        json.dumps(response, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print("META_SEARCH_OK")
    print("OUTPUT", OUTPUT)
    print("TOP_LEVEL_FIELDS", ",".join(response.keys()))
    for key in ("hits", "items", "data", "results", "papers"):
        value = response.get(key)
        if isinstance(value, list):
            print("RESULT_FIELD", key)
            print("RESULT_COUNT", len(value))
            if value:
                print("ITEM_FIELDS", ",".join(value[0].keys()))
            break


asyncio.run(main())
