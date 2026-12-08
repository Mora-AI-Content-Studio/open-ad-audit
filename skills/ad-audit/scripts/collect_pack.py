"""Write the collect pack: one search link per brand per ad library, and what to save.

Usage: python3 -I collect_pack.py ads/brand.json [--all] > ads/collect-pack.md

Meta only by default; --all adds Google Ads Transparency Center and the LinkedIn Ad Library.

The libraries only show ads to a real browser, so the person opens each link, scrolls, and saves.
"""

import json
import sys
from pathlib import Path
from urllib.parse import quote, urlencode

COUNTRIES = {"US": "US", "UK": "GB", "GB": "GB", "DE": "DE", "FR": "FR", "ES": "ES", "BR": "BR", "CA": "CA", "AU": "AU"}


def links(name, domain, market):
    country = COUNTRIES.get((market or "US").upper(), "ALL")
    meta = "https://www.facebook.com/ads/library/?" + urlencode(
        {"active_status": "all", "ad_type": "all", "country": country, "q": name, "search_type": "keyword_unordered", "media_type": "all"}
    )
    region = "anywhere" if country == "ALL" else country
    google = f"https://adstransparency.google.com/?region={region}" + (f"&domain={quote(domain)}" if domain else "")
    linkedin = "https://www.linkedin.com/ad-library/search?" + urlencode({"companyName": name})
    return meta, google, linkedin


def slug(name):
    return "".join(c.lower() if c.isalnum() else "-" for c in name).strip("-")


def main(argv=None):
    argv = list(argv if argv is not None else sys.argv[1:])
    every = "--all" in argv
    argv = [x for x in argv if x != "--all"]
    if not argv:
        print(__doc__)
        return 2
    b = json.loads(Path(argv[0]).read_text())
    brands = [(b["brand"], b.get("domain", ""))]
    for name, v in (b.get("competitors") or {}).items():
        brands.append((name, v if isinstance(v, str) else v.get("domain", "")))
    out = [
        "# Collect pack",
        "",
        "Ad libraries only show ads to a real browser, so this part is by hand. About 3 minutes a brand.",
        "",
        "For each link:",
        "",
        "1. Open it in your normal browser. On Meta, pick the brand's own page from the list if one appears, and set",
        "   the filter to all ads, active and inactive.",
        "2. Scroll to the bottom so every ad loads (on Meta, until no more appear).",
        "3. Save the page: File > Save Page As > \"Webpage, Complete\", into `ads/inbox/<brand>/`. Screenshots in the",
        "   same folder work too. What you save stays on your computer.",
        "",
        "Then tell me \"saved\". Skip any library the brand doesn't use.",
        "",
    ]
    for name, domain in brands:
        m, g, l = links(name, domain, b.get("market"))
        out += [f"## {name}", "", f"- Folder: `ads/inbox/{slug(name)}/`", f"- Meta: {m}"]
        if every:
            out += [f"- Google: {g}", f"- LinkedIn: {l}"]
        out.append("")
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
