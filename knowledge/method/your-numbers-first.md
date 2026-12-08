# Your numbers first

Purpose: know the most you can pay for a sale or a lead, and trust the numbers you judge ads by.

## Break-even and target

**For a sale**

- Profit per order = order value minus product cost, shipping and packing, and payment fees.
- Break-even cost per purchase = profit per order.
- Break-even ROAS = order value divided by profit per order.

| Profit as a share of order value | 30% | 40% | 50% | 60% | 70% |
| --- | --- | --- | --- | --- | --- |
| Break-even ROAS | 3.33 | 2.5 | 2.0 | 1.67 | 1.43 |

**For a lead**

- Value of a lead = profit per job times the share of leads that become jobs.

## Three invented examples

| | Matcha brand | Heating company | Software company |
| --- | --- | --- | --- |
| Sells | One tin, $38 | Heat pump installs | Contract software, $12,000 a year |
| Profit per sale | $24 | $3,000 a job | $9,600 in year one |
| Leads to sales | n/a | 1 in 8 | 1 in 10 |
| Break-even | $24 a purchase (ROAS 1.58) | $375 a lead | $960 a lead |
| Target | $20 a purchase | $125 a lead | $320 a lead |

The lead accounts set their targets at a third of break-even, since leads take weeks to close. That is the playbook's advice, not a rule.

## When a sale costs more than its first order

Work out 90-day profit per buyer. Use buyers whose first order was four to six months ago.

- Reorder rate = the share who ordered again within 90 days.
- Reorders each = their repeat orders in those 90 days divided by the number who reordered.
- 90-day profit per buyer = first-order profit + reorder rate x reorders each x profit per repeat order.

Then decide, as the playbook advises:

- Cost per purchase under 90-day profit: keep going, with a target that leaves the profit you want. Use 90-day profit as break-even in the stop rules.
- Over it: fix the first order (a bundle or a higher order value) before spending more.
- No 90-day history yet: cap the cost at first-order profit.

Invented example: of 400 buyers, 140 (35%) reordered within 90 days, 1.4 tins each. $24 + 0.35 x 1.4 x $24 = $35.76.

## Numbers you can trust

Make each platform count the sales or leads your store or CRM counts.

| Platform | Set up |
| --- | --- |
| Meta | Send the same events from the Meta Pixel and the Conversions API [3], with matching event name and event ID so each sale counts once [4]. New ad sets count 7-day click or 1-day view, reported by the day of the impression [5] |
| Google | Turn on enhanced conversions [6]. For leads that close later, keep auto-tagging on, save the click ID (GCLID) from the form [7], and import closed deals within 90 days of the click [8] |
| LinkedIn | Add the Insight Tag [9]. An event sent through both the tag and the Conversions API counts once [10] |

If leads phone in, count calls as leads with a tracked number. Where your CRM can send booked visits or held demos through Meta's or LinkedIn's Conversions API, count those instead. That is the playbook's advice.

## Test it

Place one order or send one form. Check it arrives in each platform and your backend, with the right value and currency.

## Which number to trust

Your store or CRM for money. Each platform's number for steering inside it.

The gap = (platform minus backend) divided by backend. Up to 30% is normal. Over 30% is a setup fault to fix first. That 30% line is practitioners' advice.

Invented example: Meta reports 61 purchases, the store shows 50. The gap is 22%.

## What the platform cannot see

The platform's AI cannot see three things. Give it each one.

- Your margin. It bids toward the target you set, so set one from your real profit.
- Which sales and leads are real. It learns from the conversion you count.
- Which claims are true. It may write new lines, so check what it adds.

## Sources

- [3] Meta for Developers. Conversions API best practices. https://developers.facebook.com/documentation/ads-commerce/conversions-api/best-practices/
- [4] Meta Business Help Center. Deduplicating Pixel and Conversions API events. https://business.facebook.com/business/help/823677331451951
- [5] Meta Business Help Center. About attribution settings. https://en-gb.facebook.com/business/help/1997130013754737
- [6] Google Ads Help. About enhanced conversions. https://support.google.com/google-ads/answer/9888656
- [7] Google Ads Help. Importing offline conversions: requirements. https://support.google.com/google-ads/answer/7012522
- [8] Google Ads Help. Offline conversion imports and enhanced conversions for leads. https://support.google.com/google-ads/answer/15081888
- [9] LinkedIn Help. The LinkedIn Insight Tag. https://www.linkedin.com/help/linkedin/answer/a427660
- [10] LinkedIn Help. Conversions API. https://www.linkedin.com/help/lms/answer/a5940202
