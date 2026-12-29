import json
import os
from datetime import datetime, timezone

OUTPUT = "market-rates.json"

data = {
    "source": "MSAMB / AGMARKNET",
    "last_updated": datetime.now(timezone.utc).isoformat(),
    "status": "Awaiting official data integration",
    "markets": [],
    "message": "No verified market rates fetched yet."
}

with open(OUTPUT, "w", encoding="utf-8") as file:
    json.dump(data, file, indent=2, ensure_ascii=False)

print("Market rates file generated.")