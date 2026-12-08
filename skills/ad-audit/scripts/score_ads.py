"""Check the ad table and score it, per brand, and against the last run.

Usage: python3 -I score_ads.py ads/table.csv --brand "<Brand>" --collected 2026-12-07 \
           [--prev ads/results.json] --out ads/results.json

The table has one row per ad (columns in common.REQUIRED). Days running is the only signal an ad library gives:
it shows an advertiser kept paying for an ad, not that the ad works. Libraries
show no spend, reach or sales, so this script reports none.
"""

import argparse
import csv
import datetime as dt
import json
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ANGLES, FORMATS, HOOK_SOURCES, OFFER_TYPES, REQUIRED, STAGES  # noqa: E402

LONG = 30
VERY_LONG = 90


def validate(rows):
    problems = []
    if rows:
        missing_cols = [c for c in REQUIRED if c not in rows[0]]
        if missing_cols:
            return [f"missing columns: {', '.join(missing_cols)}"]
    for i, r in enumerate(rows, 2):
        for col, allowed in (("angle", ANGLES), ("format", FORMATS), ("stage", STAGES), ("offer_type", OFFER_TYPES),
                             ("hook_source", HOOK_SOURCES), ("catalogue", ["yes", "no"]), ("active", ["yes", "no"]),
                             ("source", ["meta", "google", "linkedin"])):
            if (r.get(col) or "").strip() not in allowed:
                problems.append(f"row {i} ({r.get('ad_id')}): {col} '{r.get(col)}' is not in the tag list")
        for col in ("brand", "ad_id", "hook"):
            if not (r.get(col) or "").strip():
                problems.append(f"row {i}: {col} is empty")
        for col in ("first_seen", "last_seen"):
            v = (r.get(col) or "").strip()
            if v:
                try:
                    dt.date.fromisoformat(v)
                except ValueError:
                    problems.append(f"row {i}: {col} '{v}' is not YYYY-MM-DD")
    return problems


def days(r):
    try:
        a, b = dt.date.fromisoformat(r["first_seen"]), dt.date.fromisoformat(r["last_seen"])
        return (b - a).days + 1
    except (KeyError, ValueError):
        return None


def share(counter, total):
    return {k: round(v / total, 3) for k, v in counter.most_common()} if total else {}


def brand_stats(rows, collected):
    n = len(rows)
    d = [x for x in (days(r) for r in rows) if x is not None]
    active = [r for r in rows if r.get("active") == "yes"]
    new = [r for r in rows if r.get("first_seen") and (collected - dt.date.fromisoformat(r["first_seen"])).days <= 30]
    long_rows = sorted((r for r in rows if (days(r) or 0) >= LONG), key=lambda r: -(days(r) or 0))
    variants = [int(r["variants"]) for r in rows if str(r.get("variants", "")).isdigit()]
    by_angle_days = defaultdict(list)
    for r in rows:
        if days(r) is not None:
            by_angle_days[r["angle"]].append(days(r))
    return {
        "ads": n,
        "active": len(active),
        "dated": len(d),
        "median_days_running": statistics.median(d) if d else None,
        "running_30_plus": sum(1 for x in d if x >= LONG),
        "running_90_plus": sum(1 for x in d if x >= VERY_LONG),
        "new_last_30_days": len(new),
        "multi_variant_ads": sum(1 for v in variants if v > 1),
        "angle_share": share(Counter(r["angle"] for r in rows), n),
        "format_share": share(Counter(r["format"] for r in rows), n),
        "offer_type_share": share(Counter(r["offer_type"] for r in rows), n),
        "stage_share": share(Counter(r["stage"] for r in rows), n),
        "median_days_by_angle": {k: statistics.median(v) for k, v in sorted(by_angle_days.items())},
        "longest_running": [
            {"ad_id": r["ad_id"], "days": days(r), "angle": r["angle"], "hook": r["hook"][:140]} for r in long_rows[:5]
        ],
        "ad_ids": sorted(r["ad_id"] for r in rows),
    }


def gaps(brand, stats):
    me = stats.get(brand)
    if not me:
        return {}
    out = {}
    for other, s in stats.items():
        if other == brand:
            continue
        out[other] = {
            "angles_they_run_you_dont": sorted(set(s["angle_share"]) - set(me["angle_share"])),
            "formats_they_run_you_dont": sorted(set(s["format_share"]) - set(me["format_share"])),
            "offer_types_they_run_you_dont": sorted(set(s["offer_type_share"]) - set(me["offer_type_share"])),
            "their_running_30_plus": s["running_30_plus"],
        }
    return out


def compare(prev, stats):
    out = {}
    for b, s in stats.items():
        p = (prev.get("brands") or {}).get(b)
        if not p:
            continue
        before, now = set(p.get("ad_ids", [])), set(s["ad_ids"])
        moved = {}
        for a in set(p.get("angle_share", {})) | set(s["angle_share"]):
            delta = round(s["angle_share"].get(a, 0) - p.get("angle_share", {}).get(a, 0), 3)
            if abs(delta) >= 0.05:
                moved[a] = delta
        out[b] = {"new_ads": sorted(now - before), "gone_ads": sorted(before - now), "angle_share_moved": moved}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("table")
    ap.add_argument("--brand", default="", help="the brand being audited; the rest are competitors")
    ap.add_argument("--collected", default=str(dt.date.today()))
    ap.add_argument("--prev")
    ap.add_argument("--out")
    ap.add_argument("--check", action="store_true", help="only check the table")
    a = ap.parse_args(argv)
    rows = list(csv.DictReader(Path(a.table).read_text().splitlines()))
    problems = validate(rows)
    if a.check:
        print("\n".join(problems) or f"table ok: {len(rows)} rows")
        return 1 if problems else 0
    if problems:
        print("Fix the table first:")
        for p in problems[:40]:
            print("  " + p)
        return 1
    collected = dt.date.fromisoformat(a.collected)
    grouped = defaultdict(list)
    for r in rows:
        grouped[r["brand"]].append(r)
    stats, catalogue = {}, {}
    for b, rs in grouped.items():
        made = [r for r in rs if r["catalogue"] == "no"]
        cat = [r for r in rs if r["catalogue"] == "yes"]
        if made:
            stats[b] = brand_stats(made, collected)
        if cat:
            catalogue[b] = {"ads": len(cat), "active": sum(1 for r in cat if r["active"] == "yes")}
    result = {"collected": a.collected, "brand": a.brand, "brands": stats, "catalogue_ads": catalogue,
              "gaps": gaps(a.brand, stats),
              "notes": ["last_seen for an active ad is the day the page was saved: read it as 'still running on' that date",
                        "catalogue ads are counted apart; they run for as long as the catalogue does"]}
    if a.prev and Path(a.prev).exists():
        result["since_last_run"] = compare(json.loads(Path(a.prev).read_text()), stats)
    if a.out:
        if a.prev and Path(a.prev).resolve() == Path(a.out).resolve():
            Path(a.out).rename(Path(a.out).with_name(f"results-{json.loads(Path(a.out).read_text()).get('collected', 'prev')}.json"))
        Path(a.out).write_text(json.dumps(result, indent=2))
    for b, s in stats.items():
        mark = " (audited)" if b == a.brand else ""
        print(f"{b}{mark}: {s['ads']} ads, {s['active']} active, median {s['median_days_running']} days, "
              f"{s['running_30_plus']} ran 30+ days, {s['new_last_30_days']} new in 30 days")
    if a.brand not in stats:
        print(f"note: no rows for '{a.brand}', so no gaps were worked out")
    return 0


if __name__ == "__main__":
    sys.exit(main())
