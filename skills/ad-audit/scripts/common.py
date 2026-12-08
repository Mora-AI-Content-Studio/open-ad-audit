"""Shared helpers for the ad-audit scripts. Python 3 standard library only."""

import gzip
import re
import ssl
import urllib.error
import urllib.request
import zlib
from html.parser import HTMLParser

UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0 Safari/537.36 ad-audit"
)
CTX = ssl.create_default_context()

# The fixed tag lists. references/tags.md explains each one; keep the two in step.
ANGLES = [
    "problem-solution", "product-demo", "social-proof", "founder-story", "comparison",
    "offer-led", "how-to", "behind-the-scenes", "lifestyle", "ingredient-or-material",
    "objection-handling", "seasonal", "ugc-testimonial", "brand-statement", "other",
]
FORMATS = ["static", "carousel", "video", "text", "collection", "other"]
STAGES = ["cold", "warm", "retargeting", "unclear"]
OFFER_TYPES = ["discount", "free-shipping", "bundle", "free-trial", "gift", "guarantee", "none", "other"]

REQUIRED = [
    "brand", "ad_id", "source", "first_seen", "last_seen", "active", "platforms", "format",
    "angle", "hook", "hook_source", "offer", "offer_type", "proof", "cta", "stage", "variants",
    "catalogue", "landing_url",
]
# Where the hook was read from. A still or a video thumbnail can't show the first second of a video.
HOOK_SOURCES = ["copy", "image", "video-watched", "thumbnail-only"]


def fetch(url, timeout=20):
    """GET a URL. Returns (status, final_url, text). Never raises for HTTP errors."""
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "gzip, deflate"})
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
            raw = r.read(3_000_000)
            enc = (r.headers.get("Content-Encoding") or "").lower()
            if enc == "gzip":
                raw = gzip.decompress(raw)
            elif enc == "deflate":
                raw = zlib.decompress(raw)
            charset = r.headers.get_content_charset() or "utf-8"
            return r.status, r.geturl(), raw.decode(charset, "replace")
    except urllib.error.HTTPError as e:
        return e.code, url, ""
    except Exception as e:  # network errors, timeouts, bad TLS
        return 0, url, f"__error__ {type(e).__name__}: {e}"


class _Text(HTMLParser):
    SKIP = {"script", "style", "noscript", "template", "svg"}

    def __init__(self):
        super().__init__()
        self.parts, self.depth = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.depth += 1
        elif tag in ("br", "p", "div", "li", "h1", "h2", "h3", "h4", "tr", "section", "article"):
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.depth:
            self.depth -= 1

    def handle_data(self, data):
        if not self.depth:
            self.parts.append(data)


def visible_text(html):
    p = _Text()
    try:
        p.feed(html)
    except Exception:
        pass
    text = "".join(p.parts)
    text = re.sub(r"[ \t\r\f\v]+", " ", text)
    return re.sub(r"\n\s*\n+", "\n", text).strip()


PRICE_RE = re.compile(r"(?:[$£€]\s?\d[\d,]*(?:\.\d{2})?|\d[\d,]*(?:\.\d{2})?\s?(?:USD|EUR|GBP|AUD|CAD))")
PERCENT_RE = re.compile(r"\b\d{1,2}\s?%")
CODE_RE = re.compile(r"\b(?:code|use)\s+([A-Z0-9]{4,15})\b", re.I)
