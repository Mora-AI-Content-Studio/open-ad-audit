# Audit an account already running

Purpose: find what to cut in an account that is already spending, before you add anything.

## Look in this order

This order is the playbook's advice.

1. Tracking against your backend. See [Your numbers first](../method/your-numbers-first.md).
2. Ad sets that cannot reach about 50 results a week. Merge them [57].
3. Ideas Meta passes over, or that look alike.
4. Google search terms with no conversions.
5. LinkedIn settings, and lead quality in the CRM.

For a brand, start with Meta ad sets and the store gap. For an agency, audit per client before reporting. For a B2B account, add held demos from the CRM.

## What to pull

The last 30 days from the channel, as CSV by campaign, ad set and ad, with spend, results and frequency. Add your backend total for the same days and your target cost. For an agency, remove customers' names, emails and phone numbers before pasting.

## The prompt

> Here are the last 30 days from {channel} as CSV by campaign, ad set and ad, with spend, results and frequency: {paste}. My backend shows {number} orders or leads for the same days; my target cost is {target}. List: ad sets averaging under 50 results a week (Google, LinkedIn: campaigns under 10, our advice); ads with under a tenth of an even share of their ad set's spend; ads that spent over 3 x target with no result; and the platform-to-backend gap. For each, propose keep, merge or cut, with the numbers. Change nothing.

## A good answer

An invented brand spending $3,000 a week:

- Ad sets "Interest: tea" and "Retargeting 30d" average 9 and 14 purchases a week. Merge them into the main ad set.
- Ad "Promo v2" got $14 of $1,200 across its ad set's 6 ads. The even share is $200 and a tenth is $20. Cut.
- Gap: Meta 61, store 50. That is 22%.

## Check before you use it

Re-add spend and results. If the totals are off, do not use the answer.

## Then go through the checklist

Run [the common findings checklist](common-findings-checklist.md) over what the export cannot show: tracking setup, claims, landing pages, platform settings, search terms and LinkedIn audience settings.

## Cut before you add

Cut what the audit finds before adding new ads. Record each finding, its number and the date in [../templates/rerun-log.csv](../templates/rerun-log.csv). Run the audit again once learning has settled. Platform learning resets on edits, so wait a week after big changes before judging them [56].

## Report format

For each finding:

- The number and where you saw it
- What you propose: keep, merge or cut
- What you could not check from the files ("can't check from these files")
- What needs a person's sign-off

## What to hand over and what to keep

Hand over: sorting rows, doing arithmetic, listing candidates.

Keep: what to scale, change, cut or stop, and the decision to press publish.

## Sources

- [56] Meta Business Help Center. About the learning phase. https://www.facebook.com/business/help/112167992830700
- [57] Meta Business Help Center. About learning limited. https://business.facebook.com/business/help/269269737396981/
