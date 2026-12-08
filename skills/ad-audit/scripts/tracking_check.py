"""Which ad tags a public page carries.

Usage: python3 -I tracking_check.py https://example.com [more urls] [--out ads/tracking.json]

Reads the page's HTML as served. A tag loaded only through Google Tag Manager or a consent tool is
invisible here, so a missing tag is reported as "not in the page", never as "not installed".
"""

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import fetch  # noqa: E402

TAGS = {
    "meta_pixel": [r"connect\.facebook\.net/[^\"']*/fbevents\.js", r"fbq\(\s*['\"]init['\"]"],
    "google_tag": [r"googletagmanager\.com/gtag/js", r"gtag\(\s*['\"]config['\"]"],
    "google_ads": [r"['\"]AW-\d{6,}['\"]", r"googleadservices\.com/pagead/conversion"],
    "google_tag_manager": [r"googletagmanager\.com/gtm\.js", r"GTM-[A-Z0-9]{4,}"],
    "linkedin_insight": [r"snap\.licdn\.com/li\.lms-analytics", r"_linkedin_partner_id"],
    "tiktok_pixel": [r"analytics\.tiktok\.com/i18n/pixel", r"ttq\.load\("],
    "shopify": [r"cdn\.shopify\.com", r"Shopify\.theme"],
}
ID_PATTERNS = {
    "meta_pixel": r"fbq\(\s*['\"]init['\"]\s*,\s*['\"](\d{8,20})['\"]",
    "google_tag": r"gtag/js\?id=((?:G|AW|GT|DC)-[A-Z0-9]+)",
    "google_tag_manager": r"(GTM-[A-Z0-9]{4,})",
    "linkedin_insight": r"_linkedin_partner_id\s*=\s*['\"]?(\d+)",
}


def check(url):
    if not url.startswith("http"):
        url = "https://" + url
    status, final, html = fetch(url)
    row = {"url": url, "final_url": final, "status": status, "tags": {}, "notes": []}
    if status != 200 or html.startswith("__error__"):
        row["notes"].append(f"could not read the page (status {status})")
        return row
    for name, pats in TAGS.items():
        seen = any(re.search(p, html) for p in pats)
        entry = {"seen": seen}
        if seen and name in ID_PATTERNS:
            ids = sorted(set(re.findall(ID_PATTERNS[name], html)))
            if ids:
                entry["ids"] = ids
        row["tags"][name] = entry
    gtm = row["tags"]["google_tag_manager"]["seen"]
    for name, entry in row["tags"].items():
        if name in ("google_tag_manager", "shopify"):
            continue
        entry["result"] = "found" if entry["seen"] else ("not in the page; may load through Tag Manager" if gtm else "not in the page")
    if gtm:
        row["notes"].append(
            "Google Tag Manager is on the page. Tags it loads (often the Meta pixel) are not visible here; "
            "check them with the platform's own helper or the container."
        )
    if len(html) < 2000:
        row["notes"].append("very small page; it may be built by scripts after load")
    return row


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("urls", nargs="+")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    rows = [check(u) for u in a.urls]
    if a.out:
        Path(a.out).write_text(json.dumps(rows, indent=2))
    for r in rows:
        seen = [k for k, v in r["tags"].items() if v["seen"]]
        print(f"{r['url']}: {', '.join(seen) or 'no ad tags seen in the page'}")
        for n in r["notes"]:
            print(f"  note: {n}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
