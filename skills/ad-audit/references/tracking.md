# Reading the tracking check

`tracking_check.py` reads each page as the server sends it. It reports each tag as one of:

- **found**: the tag's code is in the page. The ID is listed when the code shows it.
- **not in the page; may load through Tag Manager**: Google Tag Manager is on the page, and tags inside it don't
  show in the page. Many stores load the Meta pixel this way. Don't call it missing. Tell the user to check with Meta
  Pixel Helper or the Tag Manager container.
- **not in the page**: no sign of it and no Tag Manager. It can still load through a consent tool or a plugin after
  the page opens. Call it "not seen" and suggest the platform's own helper to confirm.

A missing conversion tag only matters for a brand that runs ads on that platform. Shopify stores usually connect the
Meta pixel through Shopify's Facebook and Instagram app, which may not show in the page either.
