# Collecting the ads

Ad libraries show ads only to a real browser. Saving takes the user about three minutes a brand.

What to tell the user, in this order:

1. "Open each link in your normal browser. You don't need to log in."
2. "On Meta, if a list of pages appears, pick the brand's own page. Set the filter to all ads, active and inactive."
3. "Scroll down until no more ads load."
4. "Save the page: File > Save Page As > 'Webpage, Complete', into the brand's folder under `ads/inbox/`.
   Screenshots in that folder work too. What you save stays on your computer."
5. "Tell me when it's saved."

What not to do, even if a browser tool is available to you: don't open, scroll or save the library pages yourself,
don't call any library's internal endpoints, and don't log in. The user saves the pages.

When files come back:

- Run `parse_saved_library.py` on the saved HTML. It drops ads from other pages that a keyword search turned up and
  says how many. If it finds no ads, the page was saved before it loaded: ask for screenshots instead.
- Read screenshots yourself. One ad per file in `ads/library/<brand>/`, using `<brand>-s01` style IDs, with the
  start date shown on the card.
- If the brand runs over about 150 ads, tag the 60 longest-running and the 20 newest, and say so in the report.
- A brand with no ads in the library is a finding. Say it plainly.

Meta's library shows every running ad, and past ads only for political and issue ads and for ads delivered in the
EU, which it keeps for about a year after they stop (Meta's Ad Library help page). Say in the report which country was searched and that ads stopped long ago may be missing.
