import json
from pathlib import Path

# The pool requires FanDuel spreads. The previous updater fetched ESPN lines,
# which silently overwrote the approved FanDuel snapshot every six hours.
# Do not publish a different sportsbook's lines as FanDuel. Until a verified
# FanDuel feed is configured, leave the admin-verified odds.json untouched.

path = Path("odds.json")
if not path.exists():
    raise RuntimeError("odds.json is missing; refusing to create an unverified odds file.")

data = json.loads(path.read_text(encoding="utf-8"))
if data.get("source") != "FanDuel":
    raise RuntimeError("Odds source is not FanDuel; refusing to overwrite the current odds.")

spreads = data.get("spreads") or {}
if int(data.get("week", 0)) < 1 or len(spreads) != 32:
    raise RuntimeError("FanDuel odds snapshot is incomplete; refusing to publish it.")

print(
    f"Verified existing FanDuel snapshot for Week {data['week']} "
    f"({len(spreads)} team spreads). No ESPN overwrite performed."
)
