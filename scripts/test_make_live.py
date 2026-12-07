"""Checks the generator against the app's sanitizeLive() rules. Run: python3 scripts/test_make_live.py"""
import datetime as dt
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import make_live as m  # noqa: E402

data = json.loads((Path(__file__).parent / "festivals.json").read_text(encoding="utf-8"))
ok = True


def check(name, cond):
    global ok
    print(("✓ " if cond else "✗ ") + name)
    ok &= bool(cond)


# Every festival id referenced has a name and greetings
for f in data["fixed"] + data["dated"]:
    check(f"name for {f['id']}", f["id"] in data["names"] and data["names"][f["id"]]["lines"])

# A full year of days: output always fits the app's limits
start = dt.date(2026, 12, 1)
for i in range(400):
    d = start + dt.timedelta(days=i)
    t = m.build(d, data)["today"]
    if not (t["date"] == d.isoformat() and len(t["headline"]) <= 120 and len(t["status"]) <= 200
            and len(t["quote"]) <= 200 and len(t["lines"]) <= 5 and all(len(l) <= 300 for l in t["lines"])
            and (t["k"] == "" or re.fullmatch(r"[a-z0-9_]{2,30}", t["k"]))):
        check(f"limits on {d}", False)
        break
else:
    check("400 days within app limits", True)

# Known days
t = m.build(dt.date(2026, 12, 25), data)["today"]
check("Christmas headline", t["k"] == "christmas" and "क्रिसमस" in t["headline"] and t["lines"])
t = m.build(dt.date(2026, 12, 24), data)["today"]
check("Christmas tomorrow", t["k"] == "" and t["status"].startswith("कल क्रिसमस"))
t = m.build(dt.date(2027, 1, 13), data)["today"]
check("Lohri", t["k"] == "lohri")

sys.exit(0 if ok else 1)
