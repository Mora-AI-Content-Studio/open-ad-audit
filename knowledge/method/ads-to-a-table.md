# Ads to a table

Purpose: turn 10 to 20 running ads into one table you can sort, so patterns show up that single ads hide.

## The column set

Use these columns. The blank file is [../templates/ad-table.csv](../templates/ad-table.csv).

| Column | What to write |
| --- | --- |
| brand | The advertiser's name |
| ad_id | The library's ad ID, or your own short code if it shows none |
| source | Which library: meta, google or linkedin |
| first_seen | The start date the library shows, as YYYY-MM-DD |
| last_seen | The end date; for an ad still running, the day you looked |
| active | yes or no |
| platforms | The placements listed, if the library shows them |
| format | static, carousel, video, text, collection or other |
| angle | One tag from the fixed list in the skill's `references/tags.md`, so tables compare |
| hook | The first line of copy quoted exactly, or what the opening shows in a few words |
| hook_source | Where you read the hook: copy, image, video-watched or thumbnail-only |
| offer | What is offered, in the ad's words, or empty |
| offer_type | discount, free-shipping, bundle, free-trial, gift, guarantee, none or other |
| proof | What it shows as evidence: reviews, a demo, a photo |
| cta | What it asks for now, such as "Shop now" |
| stage | Your guess: cold, warm, retargeting or unclear |
| variants | The number N from "N ads use this creative and text", or 1 |
| catalogue | yes for ads built from a product feed, else no |
| landing_url | Where the ad links, if you can see it |

Days running is worked out from first_seen and last_seen, so it has no column of its own. The template is
[ad-table.csv](../templates/ad-table.csv), and the skill's `score_ads.py --check` checks a table against these columns.

The playbook's own prompt asks for brand, platform, format, hook, offer, proof, call to action, start date and days running. The other columns are added here so the table can feed an audit.

## Steps

1. Collect 10 to 20 ads. For each, keep the platform, start date and, for a video, a transcript of the first seconds.
2. Fill the table with the prompt below, or by hand.
3. Group the ads that share one idea on the same platform. Name each idea in one sentence.
4. On Meta, mark ideas running 30 days or more.
5. Check the result (below).

## The prompt

> Below are {number} ads from {brands}, each with its platform, start date and, for a video, a transcript of its first seconds. For each ad, return one row: brand, platform, format, the hook (quote the first line or first spoken words exactly), the offer, the proof shown, the call to action, the start date, and days running as of {today's date}. If an ad shows no start date, write "none" and leave days blank. Then group ads that share one idea on the same platform, and name each idea in one sentence. Mark the Meta ideas running 30 days or more. Quote, don't paraphrase; where you can't read something, write "can't read". Ads: {paste text, transcripts or screenshots}

## What a good answer looks like

An invented example for a matcha brand, three rows of fourteen:

| Brand | Hook, quoted | Offer | Proof | Started | Days |
| --- | --- | --- | --- | --- | --- |
| A | "Swap your second coffee." | 15% off first order | Review count shown | 12 Sep | 84 |
| B | "Whisk it in 30 seconds." | Free whisk over $50 | Whisking video | 20 Nov | 15 |
| C | "Grown in the shade for 3 weeks." | None | Farm photo | 2 Oct | 64 |

Idea 1, from brand A and two others: matcha in place of the afternoon coffee. Running 30 days or more.

## Check before you use it

- Compare three quoted hooks with the ads, word for word.
- Recount two "days running" values by hand.
- Check that "can't read" appears where a screenshot was unclear, not a guess.

## Next

Sort by days running, then by variants. See [Days running as a signal](days-running-as-a-signal.md). Then list what the ads do not answer: [Questions no ad answers](questions-no-ad-answers.md).

## Sources

Prompt and example from the guide [Paid ads with AI](https://www.mora-marketer.com/guides/agent-era). Library facts: see [Reading an ad in a library](reading-an-ad-in-a-library.md).
