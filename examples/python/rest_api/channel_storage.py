import asyncio
import os
from datetime import UTC, datetime, timedelta

from meshagent.api import Meshagent


async def main():
    project_id = os.environ["MESHAGENT_PROJECT_ID"]
    channel_id = os.environ["MESHAGENT_CHANNEL_ID"]
    end = datetime.now(UTC)
    async with Meshagent(token=os.environ["MESHAGENT_API_KEY"]) as client:
        rows = await client.get_usage(
            project_id,
            report="storage_inventory",
            start=end - timedelta(days=7),
            end=end,
            annotations={"meshagent.io/storage.channel_id": channel_id},
        )

    if not rows:
        print("No matching channel data in the latest inventory for this period.")
        return

    total = sum(row["usage"]["stored_bytes"] for row in rows)
    print(rows[0]["measured_at"], channel_id, total, "bytes")
    for row in rows:
        if row["artifact_id"]:
            print(
                "  Artifact", row["artifact_id"], row["usage"]["stored_bytes"], "bytes"
            )


if __name__ == "__main__":
    asyncio.run(main())
