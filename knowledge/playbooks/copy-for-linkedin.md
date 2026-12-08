# Copy for LinkedIn

Purpose: write a LinkedIn document ad with a lead form, where each preview page is useful on its own.

## Limits

| Field | Characters |
| --- | --- |
| Introductory text | 150 before it is cut; 3,000 maximum [20] |
| Headline | 70 before it is cut; 200 maximum [20] |
| Lead form headline | 60 [25] |
| Lead form details | 160 [25] |
| Custom questions | Up to 3 per form [25] |

## What the platform says

- Use 3 to 4 preview pages for lead generation, up to 10 [27, 28].
- The headline starts as the file name, so replace it [29].
- LinkedIn rewrites your introductory text on request [20]. Accelerate drafts whole ads [20]. Edit the draft in your voice and check its claims.

## Steps

1. Gather your source sheet, your customers' unanswered questions (see [Questions no ad answers](../method/questions-no-ad-answers.md)) and one sales call note.
2. Run the prompt below.
3. Check that each of the first pages gives a usable point before the form.
4. Strike any number the model added.
5. Build a claim list: [checking claims](../method/checking-claims.md).

## The prompt

> Here is my source sheet: {paste}. Here are my customers' unanswered questions: {paste}. Here is a sales call note: {paste}. Write a LinkedIn document ad for {job titles} at {company type}: introductory text whose first 150 characters stand alone, a headline of up to 70 characters, and the full text of a {number}-page document whose first 3 pages each give a usable point before the form. Then a lead form headline of up to 60 characters, details of up to 160, and one custom question about buying intent. Use no number, result or claim that isn't in my source sheet; list each claim with its source line.

## A good answer

An invented example for a software company, opening only:

- Headline: "The contract renewal checklist for finance teams"
- Page 1: "Twelve dates decide what a contract costs you next year: notice deadline, price review, auto-renewal..."
- Form headline: "Get the full renewal checklist"
- Custom question: "When does your next contract renewal fall?"

## Check before you use it

- Each preview page is useful alone.
- The form headline repeats the ad's promise.
- No number, result or claim is missing from the source sheet.

## Build notes from the playbook

For the invented software company:

- One campaign per audience, by job title and company size.
- Bidding: start with maximum delivery or LinkedIn's recommended bid. A manual bid set too low may not spend the budget [64].
- Audience Network and audience expansion off at first, so spend stays on the audience you chose (practitioners' advice).
- Check audience size before spend. At $430 a day, a few thousand people would see the ads many times a week (our advice).
- Read frequency weekly. When it climbs while click rate falls, add an idea.
- Send held demos back from the CRM through the Conversions API, where the CRM supports it, so LinkedIn counts demos as well as form fills [10].
- The minimum budget is $10 a day [61], and a day can spend up to 100% over its budget [62].
- A vendor study of more than 70 B2B software companies found an average cost per click of $15.72 in its latest quarter [65]. At that cost, $3,000 buys about 190 clicks. Treat it as a planning figure from one vendor's study, not a benchmark.

Edits to audience, bid or ads restart Accelerate's learning [54]. A test of Accelerate against Classic runs 14 days at least [54].

## Sources

- [10] LinkedIn Help. Conversions API. https://www.linkedin.com/help/lms/answer/a5940202
- [20] LinkedIn Help. Single image ad specifications. https://www.linkedin.com/help/lms/answer/a425615
- [25] LinkedIn Help. Lead Gen Form specifications. https://www.linkedin.com/help/lms/answer/a423364
- [27] LinkedIn. Document Ads getting started guide (PDF). https://business.linkedin.com/content/dam/lem/business/en/advertise/ads/sponsored-content/linkedin-document-ads-getting-started-guide.pdf
- [28] LinkedIn. Document Ads best practices guide (PDF). https://business.linkedin.com/content/dam/lem/business/en/advertise/ads/sponsored-content/linkedin-document-ads-best-practices-guide.pdf
- [29] LinkedIn Help. Document ad specifications. https://www.linkedin.com/help/lms/answer/a493903
- [54] LinkedIn. Accelerate getting started guide (PDF). https://business.linkedin.com/content/dam/lem/business/en/advertise/linkedin-accelerate/Accelerate-Getting-Started-Guide.pdf
- [61] LinkedIn. Maximize your budget. https://business.linkedin.com/advertise/ads/best-practices/maximize-your-budget
- [62] LinkedIn Help. Daily and lifetime budgets. https://www.linkedin.com/help/lms/answer/a422101
- [64] LinkedIn Help. Bidding options. https://www.linkedin.com/help/lms/answer/a422123
- [65] HockeyStack Labs. LinkedIn Ads benchmark report 2025. 15 December 2025. Vendor study of more than 70 B2B software companies. https://www.hockeystack.com/lab-blog-posts/linkedin-ads-benchmarks
