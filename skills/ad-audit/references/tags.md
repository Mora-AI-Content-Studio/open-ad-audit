# Table columns and tags

One row per ad in `ads/table.csv`. `scripts/score_ads.py --check` refuses a missing column, an empty brand, ad ID or
hook, a date that isn't YYYY-MM-DD, and any tag outside these lists, so runs stay comparable.

| Column | What goes in it |
| --- | --- |
| `brand` | The brand as named in `brand.json` |
| `ad_id` | The library's ID (Meta "Library ID"), or `<brand>-s01` for an ad read from a screenshot |
| `source` | `meta`, `google` or `linkedin` |
| `first_seen` | Start date, `YYYY-MM-DD` |
| `last_seen` | End date; for a running ad, the day the page was saved |
| `active` | `yes` or `no` |
| `platforms` | As shown, `;`-separated, or empty (saved Meta pages show platforms as icons) |
| `format` | One of: `static`, `carousel`, `video`, `text`, `collection`, `other` |
| `angle` | One tag from the list below |
| `hook` | The first line of copy quoted exactly, or what the opening shows in a few words |
| `hook_source` | `copy`, `image`, `video-watched` or `thumbnail-only` |
| `offer` | The offer in the ad's words, or empty |
| `offer_type` | `discount`, `free-shipping`, `bundle`, `free-trial`, `gift`, `guarantee`, `none`, `other` |
| `proof` | The proof the ad shows (reviews, a number, press, an expert), or empty |
| `cta` | The button, such as "Shop now" |
| `stage` | Your guess from the copy: `cold`, `warm`, `retargeting`, `unclear` |
| `variants` | The number N from "N ads use this creative and text", or 1 |
| `catalogue` | `yes` for ads built from a product feed, else `no` |
| `landing_url` | Where the ad links, if known |

## Angles

| Tag | Use when the ad mainly... |
| --- | --- |
| `problem-solution` | names a problem, then the product as the answer |
| `product-demo` | shows the product working |
| `social-proof` | leads with reviews, ratings, counts of customers or people using it |
| `founder-story` | a founder or maker speaks or is quoted |
| `comparison` | sets the product against another option or the old way |
| `offer-led` | leads with a price, discount or deal |
| `how-to` | teaches something, with the product in it |
| `behind-the-scenes` | shows how it's made or the team |
| `lifestyle` | shows the life around the product more than the product |
| `ingredient-or-material` | leads with what it's made of |
| `objection-handling` | answers a doubt (price, taste, size, setup) |
| `seasonal` | ties to a date, holiday or season |
| `ugc-testimonial` | a customer or creator talks to camera or writes in their voice |
| `brand-statement` | a line about the brand's values or name, with no product point |
| `other` | none fits; say why in the report |
