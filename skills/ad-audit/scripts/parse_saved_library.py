"""Split a saved Meta Ad Library page into one file per ad.

Usage: python3 -I parse_saved_library.py ads/inbox/<brand>/*.html --brand "<Brand>" --out ads/library/<brand> [--collected 2026-12-07]

Best effort: Meta changes its page often. Every ad file keeps the raw card text, so Claude can read what
the parser missed. Screenshots are not parsed here; Claude reads them directly.
"""

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import visible_text  # noqa: E402

MONTHS = {m: i for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
DATE = r"(\d{1,2} [A-Z][a-z]{2,8},? \d{4}|[A-Z][a-z]{2,8} \d{1,2},? \d{4})"
CTAS = ["Shop now", "Learn more", "Sign up", "Order now", "Get offer", "Book now", "Download", "Subscribe",
        "Contact us", "Apply now", "Get quote", "Watch more", "Send message", "Install now", "See menu", "Buy now",
        "Get started", "Try for free", "Request time", "Listen now", "Play game", "See more", "Donate now"]
CTA_SET = {c.lower() for c in CTAS}


def parse_date(s):
    s = s.replace(",", "").strip()
    parts = s.split()
    try:
        if parts[0].isdigit():
            d, m, y = int(parts[0]), MONTHS[parts[1][:3].lower()], int(parts[2])
        else:
            m, d, y = MONTHS[parts[0][:3].lower()], int(parts[1]), int(parts[2])
        return dt.date(y, m, d)
    except (KeyError, ValueError, IndexError):
        return None


def parse_card(chunk, collected):
    ad = {"ad_id": "", "active": "", "first_seen": "", "last_seen": "", "days_running": None,
          "platforms": "", "variants": 1, "has_versions": False, "format_guess": "static-or-carousel",
          "link_domain": "", "link_headline": "", "primary_text": "", "cta": "", "raw": chunk.strip()[:4000]}
    chunk = chunk.replace("\u200b", "")
    # The Active/Inactive label printed before the next card's "Library ID" belongs to that card.
    chunk = re.sub(r"\n\s*(Active|Inactive)\s*$", "", chunk.rstrip())
    m = re.match(r"\s*(\d{6,20})", chunk)
    if m:
        ad["ad_id"] = m.group(1)
    rng = re.search(DATE + r"\s*[-–]\s*" + DATE, chunk)
    start = re.search(r"Started running on\s+" + DATE, chunk)
    if rng:
        a, b = parse_date(rng.group(1)), parse_date(rng.group(2))
        ad.update(first_seen=str(a or ""), last_seen=str(b or ""), active="no")
    elif start:
        a = parse_date(start.group(1))
        ad.update(first_seen=str(a or ""), last_seen=str(collected), active="yes")
    if ad["first_seen"] and ad["last_seen"]:
        ad["days_running"] = (dt.date.fromisoformat(ad["last_seen"]) - dt.date.fromisoformat(ad["first_seen"])).days + 1
    v = re.search(r"(\d+)\s+ads use this creative and text", chunk)
    if v:
        ad["variants"] = int(v.group(1))
    ad["has_versions"] = "multiple versions" in chunk
    vid = re.search(r"\b\d+:\d\d / (\d+:\d\d)\b", chunk)
    if vid:
        ad["format_guess"] = "video"
        ad["video_length"] = vid.group(1)
    dom = re.search(r"^\s*((?:WWW\.)?[A-Z0-9-]+(?:\.[A-Z0-9-]+)*\.[A-Z]{2,})\s*$\n\s*(.+)$", chunk, re.M)
    if dom:
        ad["link_domain"], ad["link_headline"] = dom.group(1).lower(), dom.group(2).strip()[:200]
    # Platforms show as icons, so a saved page usually has no platform names in its text.
    plats = [p for p in ("Facebook", "Instagram", "Messenger", "Audience Network", "Threads") if p in chunk]
    ad["platforms"] = ";".join(plats)
    for ln in chunk.split("\n"):
        if ln.strip().lower() in CTA_SET:
            ad["cta"] = ln.strip()
            break
    pn = re.search(r"^\s*([^\n]+?)\s*\n\s*Sponsored\s*$", chunk, re.M)
    ad["page_name"] = pn.group(1).strip() if pn else ""
    after = chunk.split("Sponsored", 1)
    if len(after) == 2:
        lines = [ln.strip() for ln in after[1].split("\n") if ln.strip()]
        body = []
        for ln in lines:
            if ln.lower() in CTA_SET or ln in ("Active", "Inactive") or re.match(r"^[A-Z0-9.-]+\.[A-Z]{2,}$", ln) or re.match(r"^\d+:\d\d / \d+:\d\d$", ln):
                break
            body.append(ln)
        ad["primary_text"] = "\n".join(body)[:2000]
    return ad


def parse_html(html, collected):
    text = visible_text(html)
    chunks = re.split(r"Library ID:\s*", text)[1:]
    return [parse_card(c, collected) for c in chunks]


def write(ads, brand, out):
    out.mkdir(parents=True, exist_ok=True)
    for i, ad in enumerate(ads, 1):
        name = ad["ad_id"] or f"ad{i:03d}"
        head = {k: v for k, v in ad.items() if k != "raw"}
        body = ["---", json.dumps({"brand": brand, "source": "meta", **head}, indent=1), "---", "",
                "## Raw card text", "", ad["raw"], ""]
        (out / f"{name}.md").write_text("\n".join(body))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--brand", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--collected", default=str(dt.date.today()))
    a = ap.parse_args(argv)
    collected = dt.date.fromisoformat(a.collected)
    seen, ads = set(), []
    for f in a.files:
        for ad in parse_html(Path(f).read_text(errors="replace"), collected):
            key = ad["ad_id"] or ad["raw"][:200]
            if key not in seen:
                seen.add(key)
                ads.append(ad)
    names = sorted({x["page_name"] for x in ads if x.get("page_name")})
    other = [x for x in ads if x.get("page_name") and x["page_name"].lower() != a.brand.lower()]
    if ads and len(other) == len(ads):
        print(f"{a.brand}: no ads from a page named exactly '{a.brand}'. Pages found: {', '.join(names[:10])}")
        print("  rerun with --brand set to the brand's page name as Meta shows it")
        return 1
    if other:
        names = sorted({x["page_name"] for x in other})
        print(f"  {len(other)} ads came from other pages ({', '.join(names[:5])}); they are left out")
        print("  a keyword search returns every page that mentions the name; pick the brand's own page on Meta next time")
        ads = [x for x in ads if x not in other]
    write(ads, a.brand, Path(a.out))
    dated = sum(1 for x in ads if x["first_seen"])
    print(f"{a.brand}: {len(ads)} ads, {dated} with dates, written to {a.out}")
    if ads and dated < len(ads):
        print("  some cards had no dates; read their raw text or a screenshot")
    if not ads:
        print("  no ads found; the page may not have finished loading before saving. Use screenshots instead.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
