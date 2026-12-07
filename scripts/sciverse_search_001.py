import asyncio
import json
from pathlib import Path

from sciverse import AgentToolsClient


QUERY = (
    "Li6-xPS5-xCl1+x argyrodite chlorine content annealing temperature "
    "anion disorder room-temperature ionic conductivity"
)
OUTPUT = Path(__file__).resolve().parents[1] / "data" / "raw" / "sciverse" / "semantic_search_001.json"


def console_safe(value: object) -> str:
    return str(value).encode("ascii", "backslashreplace").decode("ascii")


async def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    async with AgentToolsClient() as client:
        response = await client.semantic_search(
            query=QUERY,
            top_k=10,
            mode="balanced",
        )

    OUTPUT.write_text(
        json.dumps(response, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    hits = response.get("hits", [])
    print("SEARCH_OK")
    print("HIT_COUNT", len(hits))
    print("OUTPUT", OUTPUT)
    for index, hit in enumerate(hits[:10], start=1):
        title = hit.get("title") or hit.get("metadata", {}).get("title") or "<no title>"
        print(f"{index}. {console_safe(title)}")


asyncio.run(main())
