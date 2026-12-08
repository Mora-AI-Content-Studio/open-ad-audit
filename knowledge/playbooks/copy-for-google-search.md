# Copy for Google Search

Purpose: write one responsive search ad for a keyword theme, with every line sourced.

## Limits

| Field | Limit |
| --- | --- |
| Headlines | 3 to 15, each up to 30 characters [23] |
| Descriptions | Up to 4, each up to 90 characters [23] |
| Demand Gen headlines | 1 to 5, up to 40 characters; one of 30 or fewer [24] |

## What Google says

- Pin a headline only if it must always show. Google advises against pinning for most advertisers [23].
- Google reports 6.6% more conversions at a similar cost from a second search ad per ad group. That is Google's own data [23].
- AI Max writes extra text from your site [21]. Once its final URL expansion is on, Google ignores pins [2].

## Steps

1. Pick one keyword theme.
2. Gather your source sheet, the landing page's headline and first paragraph, and, if the campaign has run, the top 20 search terms for the theme.
3. Run the prompt below.
4. Cut every line with no source.
5. Count characters with a character counter.
6. Check that the landing page repeats the promise: [last check before spend](last-check-before-spend.md).

## The prompt

> Here is my source sheet: {paste}. Here is the landing page's headline and first paragraph: {paste}. Here are the top 20 search terms for this theme, if the campaign has run: {paste}. Write one responsive search ad for the keyword theme {theme}: up to 15 headlines of up to 30 characters and 4 descriptions of up to 90. Use the words of the search terms where they fit. At least 3 headlines include the keyword, 3 state the offer and 3 state a proof. Put no prices in headlines. Use only claims in my source sheet, list each with its source line, and if you can't source 15 headlines, stop and say how many you have.

## A good answer, with a person's edit

An invented example for a heating company, theme "heat pump installation", 5 of 15 headlines:

| Headline | Count | Source |
| --- | --- | --- |
| Heat Pump Installation Quotes | 29 | Keyword |
| Book a Free Home Survey | 23 | Offer page |
| Fixed Price, No Trip Fee | 24 | Pricing page |
| Licensed Installers Since 2009 | 30 | About page |
| Lowest Prices in Town | 21 | No source: cut |

## Check before you use it

- Cut every line with no source. "Lowest Prices in Town" is a claim, not a keyword.
- Do not pin unless a line must always show.
- Read the headlines on their own and in pairs, since Google combines them.
- If the model cannot source 15 headlines, accept fewer.

## After it runs

Read the search terms report each week. Group the terms into themes. For each, decide keep, exclude or watch. Mark a low-volume term for a high-value service as watch, not exclude. Give exclusions as phrase match, or exact where phrase would block good searches. Also list any term that spent more than three times your target with no conversion.

The prompt for this:

> Here is Google's search terms report for {dates} as CSV (search term, match type, cost, conversions), my target cost of {target}, what a lead or sale is worth for each service {value of a lead or sale by service}, and my source sheet: {paste}. Group the terms into themes; for each, say keep, exclude or watch, with the reason; mark a low-volume term for a high-value service watch, not exclude. List any term that spent more than {your target x 3, as a number} with no conversion. Give exclusions as phrase match, or exact where phrase would block good searches. Say how the account's overall cost per conversion compares with my target. Change nothing; only propose.

Check that the costs add up to the report's total, and add the exclusions yourself.

## Sources

- [2] Google Ads Help. AI Max for Search: requirements and settings. https://support.google.com/google-ads/answer/15909989 and https://support.google.com/google-ads/answer/15910187
- [21] Google Ads Help. About AI Max for Search campaigns. https://support.google.com/google-ads/answer/15910366
- [23] Google Ads Help. About responsive search ads. https://support.google.com/google-ads/answer/7684791
- [24] Google Ads Help. Demand Gen asset specifications. https://support.google.com/google-ads/answer/17091672
