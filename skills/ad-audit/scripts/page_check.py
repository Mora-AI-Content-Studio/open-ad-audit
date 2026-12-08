"""Does each ad's landing page carry what the ad promised?

Usage: python3 -I page_check.py ads/table.csv [--brand "<Brand>"] --out ads/landing-pages.json

For each landing URL in the table: is it reachable, is there real text before scripts run, are prices in
plain text, and do the ad's offer terms (percentages, prices, codes, free shipping, guarantees) appear on the
page. A term "not found" means not in the page as served; it may appear after scripts run or in a popup.
"""

import argparse
import csv
import json
import re
import sys
import time
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CODE_RE, PERCENT_RE, PRICE_RE, fetch, visible_text  # noqa: E402

PHRASES = ["free shipping", "free delivery", "money-back", "money back", "guarantee", "free trial", "free gift",
           "bundle", "buy one", "bogo", "subscribe", "first order", "sale"]


def offer_terms(text):
    t = text or ""
    terms = set(PRICE_RE.findall(t)) | {p.replace(" ", "") for p in PERCENT_RE.findall(t)}
    terms |= {c.upper() for c in CODE_RE.findall(t)}
    low = t.lower()
    terms |= {p for p in PHRASES if p in low}
    return sorted(terms)


def norm(s):
    return re.sub(r"\s+", "", s.lower())


def check(url, ads):
    status, final, html = fetch(url)
    row = {"url": url, "final_url": final, "status": status, "ads": [a["ad_id"] for a in ads], "notes": []}
    if status != 200 or html.startswith("__error__"):
        row["notes"].append(f"could not read the page (status {status})")
        return row
    text = visible_text(html)
    row["text_chars"] = len(text)
    row["prices_in_text"] = sorted(set(PRICE_RE.findall(text)))[:12]
    if len(text) < 500:
        row["notes"].append("under 500 characters of text before scripts run; the page may be built by scripts")
    page = norm(text)
    matched, missing = set(), set()
    for a in ads:
        for term in offer_terms(" ".join([a.get("offer", ""), a.get("hook", "")])):
            (matched if norm(term) in page else missing).add(term)
    row["offer_terms_found"] = sorted(matched)
    row["offer_terms_not_found"] = sorted(missing - matched)
    return row


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("table")
    ap.add_argument("--brand")
    ap.add_argument("--out")
    ap.add_argument("--max", type=int, default=25)
    a = ap.parse_args(argv)
    by_url = defaultdict(list)
    for r in csv.DictReader(Path(a.table).read_text().splitlines()):
        if a.brand and r.get("brand") != a.brand:
            continue
        u = (r.get("landing_url") or "").strip()
        if u.startswith("http"):
            by_url[u.split("#")[0]].append(r)
    rows = []
    for i, (u, ads) in enumerate(list(by_url.items())[: a.max]):
        if i:
            time.sleep(1)
        rows.append(check(u, ads))
    if a.out:
        Path(a.out).write_text(json.dumps(rows, indent=2))
    for r in rows:
        miss = r.get("offer_terms_not_found") or []
        print(f"{r['url']}: status {r['status']}" + (f", ad terms not on the page: {', '.join(miss)}" if miss else ""))
        for n in r["notes"]:
            print(f"  note: {n}")
    if len(by_url) > a.max:
        print(f"checked {a.max} of {len(by_url)} pages; raise --max to check more")
    return 0


if __name__ == "__main__":
    sys.exit(main())
