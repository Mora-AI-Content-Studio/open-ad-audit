# Common findings checklist

Purpose: the 14 things an ad audit usually turns up, with how to spot each one and what to do. Work down the list in order, because the first ones make the later numbers unreliable.

The order follows the playbook's audit advice: tracking first, then structure, then ideas, then claims, then what the platform's AI changed. Thresholds marked "our advice" or "practitioners' advice" are the playbook's rules of thumb, not platform rules.

## Numbers and tracking

### 1. The platform and your backend disagree by more than 30%

- **Spot it:** (platform results minus backend results) divided by backend results. Up to 30% is normal (our advice).
- **Do:** over 30%, pause new spend until tracking is fixed. See [Your numbers first](../method/your-numbers-first.md).

### 2. The counted conversion is not a real sale or lead

- **Spot it:** place one order or send one form. Check it arrives with the right value and currency in each platform and your backend.
- **Do:** count purchases or qualified leads, not clicks or page views. For phone leads, count calls from a tracked number.

### 3. Meta events are sent twice, or without a shared event ID

- **Spot it:** Pixel and Conversions API both send events, but names and event IDs do not match [3, 4].
- **Do:** send matching event name and event ID so each sale counts once.

### 4. Google or LinkedIn leads never report their outcome

- **Spot it:** Google: enhanced conversions off, or no click ID (GCLID) saved from the form [6, 7]. LinkedIn: no Insight Tag [9].
- **Do:** turn on enhanced conversions, save the GCLID and import closed deals within 90 days of the click [8]. Add the Insight Tag. An event sent through both tag and Conversions API counts once [10].

### 5. No break-even or target cost

- **Spot it:** nobody can say the most a sale or lead may cost.
- **Do:** work out profit per order or value per lead, then set a target. The lead accounts in the playbook use a third of break-even (our advice).

## Structure and spend

### 6. Ad sets too small to leave learning

- **Spot it:** Meta ad sets averaging under about 50 results a week [56, 57]. For Google and LinkedIn, campaigns under 10 results a week (our advice).
- **Do:** merge them into the main ad set. "Learning limited" is not a penalty. Meta's fixes are to combine ad sets or raise the budget [57].

### 7. Ads that look alike counted as one idea

- **Spot it:** cover the words. If two pictures could swap places, they are one idea. Many versions of one picture are likely to be grouped as one [17].
- **Do:** replace look-alikes with ideas that use a different question, proof or format. See [Ideas that differ](../method/ideas-that-differ.md).

### 8. Ads Meta passes over, or that spent with no result

- **Spot it:** an ad with under a tenth of an even share of its ad set's spend; an ad that spent over 3 times target with no result (our advice).
- **Do:** cut or replace. Row 2 and row 4 of the stop rules in [Weekly review and stop rules](weekly-review-and-stop-rules.md).

### 9. Too many ideas for the budget

- **Spot it:** weekly budget divided by (3 times target) is lower than the number of ideas running.
- **Do:** keep only the ideas the budget can judge. Five per ad set at most (our advice).

## Words and pages

### 10. Old prices and offers still in ads, briefs or pages

- **Spot it:** search every file, ad and feed for the old price and end date.
- **Do:** update the source sheet first, then each file, then the landing page. See [Checking claims](../method/checking-claims.md).

### 11. Claims with no source, or lines that imply a personal trait

- **Spot it:** build a claim list for each ad. Mark every claim with its source line. Meta bars ads that assert or imply a trait such as health, age or money [35].
- **Do:** cut every "no source" line or find the source. Watch for drift, such as "reviews" becoming "buyers".

### 12. The landing page does not keep the ad's promise

- **Spot it:** click each ad as a customer would. The promise, offer and price should show without scrolling (our advice).
- **Do:** change the page or the ad. Check that every link carries UTM tags in one pattern.

## What the platform's AI changed

### 13. Platform settings changed the ad, or widened where it runs

- **Spot it:** Meta creative enhancements, some on by default; they switch off only in Advanced preview [1]. Once Google AI Max is on, text customisation and final URL expansion are on by default, and pins are ignored [2]. Performance Max URL expansion is on by default with automatic assets [52]. Read the search terms report for terms with no conversions. Check the channel report if a quarter of Performance Max spend goes to YouTube or Display with no conversions (practitioners' advice).
- **Do:** preview and accept each change or switch it off. List text the platform wrote and check every claim in it. Add exclusions for search terms that spend with no result.

### 14. LinkedIn spend outside the audience, or leads that do not become demos

- **Spot it:** audience expansion or LinkedIn Audience Network on; a manual bid set too low [64]; frequency up while click rate falls; requests steady but held demos down (practitioners' advice and our advice).
- **Do:** switch expansion and the network off at first. Size the audience so weekly frequency stays under about 3 (practitioners' advice). Sort leads by ad, using the CRM's source or UTM field, and judge held demos only for requests older than your lag.

## How to report it

For each finding give: the number, where you saw it, what you propose, and what you could not check. Use [../templates/rerun-log.csv](../templates/rerun-log.csv) to record it and check again later.

## Sources

- [1] Meta Business Help Center. Advantage+ creative enhancements. https://business.facebook.com/business/help/1082295769403815
- [2] Google Ads Help. AI Max for Search. https://support.google.com/google-ads/answer/15909989
- [3] Meta for Developers. Conversions API best practices. https://developers.facebook.com/documentation/ads-commerce/conversions-api/best-practices/
- [4] Meta Business Help Center. Deduplicating Pixel and Conversions API events. https://business.facebook.com/business/help/823677331451951
- [6] Google Ads Help. About enhanced conversions. https://support.google.com/google-ads/answer/9888656
- [7] Google Ads Help. Importing offline conversions: requirements. https://support.google.com/google-ads/answer/7012522
- [8] Google Ads Help. Offline conversion imports and enhanced conversions for leads. https://support.google.com/google-ads/answer/15081888
- [9] LinkedIn Help. The LinkedIn Insight Tag. https://www.linkedin.com/help/linkedin/answer/a427660
- [10] LinkedIn Help. Conversions API. https://www.linkedin.com/help/lms/answer/a5940202
- [17] Meta for Business. Demystifying creative diversification. https://business.meta.com/news/demystifying-creative-diversification/
- [35] Meta Transparency Center. Privacy violations and personal attributes. https://transparency.meta.com/policies/ad-standards/objectionable-content/privacy-violations-personal-attributes/
- [52] Google Ads Help. About final URL expansion in Performance Max. https://support.google.com/google-ads/answer/11189316
- [56] Meta Business Help Center. About the learning phase. https://www.facebook.com/business/help/112167992830700
- [57] Meta Business Help Center. About learning limited. https://business.facebook.com/business/help/269269737396981/
- [64] LinkedIn Help. Bidding options. https://www.linkedin.com/help/lms/answer/a422123
