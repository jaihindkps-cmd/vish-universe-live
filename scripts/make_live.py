"""Builds live.json for the Vish Universe app from scripts/festivals.json.

Run daily (GitHub Actions) or by hand:  python3 scripts/make_live.py [--date YYYY-MM-DD]
Standard library only. Dates are in India time (IST).
"""
import argparse
import datetime as dt
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
MONTHS = ["जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"]
QUOTES = [
    "जो मिला उसके लिए आभार जताना ही सबसे बड़ा त्योहार है।",
    "छोटी-सी शुभकामना भी किसी का पूरा दिन बदल सकती है।",
    "रिश्ते संदेशों से नहीं, याद रखने से गहरे होते हैं।",
    "आज का अच्छा काम ही कल की सबसे अच्छी याद बनता है।",
    "मुस्कान बाँटने से घटती नहीं, बढ़ती है।",
    "हर नया दिन एक नई शुरुआत का निमंत्रण है।",
    "मेहनत और धैर्य साथ हों तो कोई लक्ष्य दूर नहीं।",
    "परिवार और दोस्तों के साथ बिताया समय ही असली पूँजी है।",
    "सम्मान देने वाला ही सम्मान पाता है।",
    "जहाँ प्रेम है, वहीं उत्सव है।",
    "अच्छे विचार ही अच्छे दिन की नींव रखते हैं।",
    "दूसरों की खुशी में शामिल होना सबसे सुंदर शुभकामना है।",
    "सादगी में ही सबसे बड़ी सुंदरता है।",
    "कृतज्ञ मन हर दिन को पर्व बना देता है।",
]


def events(data, start, days):
    """All (date, id) pairs from start (inclusive) for the next `days` days, sorted."""
    end = start + dt.timedelta(days=days)
    out = []
    for f in data["fixed"]:
        for y in (start.year, start.year + 1):
            try:
                d = dt.date(y, f["m"], f["d"])
            except ValueError:
                continue
            if start <= d < end:
                out.append((d, f["id"]))
    for f in data["dated"]:
        d = dt.date.fromisoformat(f["date"])
        if start <= d < end:
            out.append((d, f["id"]))
    seen, uniq = set(), []
    for e in sorted(out):
        if e not in seen:
            seen.add(e)
            uniq.append(e)
    return uniq


def join_hi(parts):
    return parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " और " + parts[-1]


def build(today, data):
    names = data["names"]
    ev = events(data, today, 45)
    now = [k for d, k in ev if d == today]
    tomorrow = [k for d, k in ev if d == today + dt.timedelta(days=1)]
    later = [(d, k) for d, k in ev if d > today + dt.timedelta(days=1)][:2]

    status = []
    if tomorrow:
        status.append(f"कल {join_hi([names[k]['hi'] for k in tomorrow])} है।")
    if later:
        status.append(join_hi([f"{d.day} {MONTHS[d.month - 1]} को {names[k]['hi']}" for d, k in later]) + "।")
    if not status:
        status.append("आने वाले दिनों में कोई बड़ा पर्व नहीं — जन्मदिन और ख़ास दिनों की शुभकामनाएँ भेजें।")

    t = {
        "date": today.isoformat(),
        "k": now[0] if now else "",
        "headline": f"आज {join_hi([names[k]['hi'] for k in now])} है" if now else "",
        "status": " ".join(status),
        "quote": QUOTES[today.toordinal() % len(QUOTES)],
        "lines": [l for k in now for l in names[k]["lines"]][:5],
    }
    return {"today": t, "extra": {"items": []}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", help="YYYY-MM-DD (default: today in IST)")
    ap.add_argument("--out", default=str(ROOT / "live.json"))
    a = ap.parse_args()
    today = dt.date.fromisoformat(a.date) if a.date else dt.datetime.now(IST).date()
    data = json.loads((ROOT / "scripts" / "festivals.json").read_text(encoding="utf-8"))
    live = build(today, data)
    Path(a.out).write_text(json.dumps(live, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(live, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
