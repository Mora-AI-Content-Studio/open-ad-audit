# Running it across clients

Purpose: set up one working week, one report shape and one set of files for an agency that runs ads for several clients.

These are the playbook's advice for agencies.

## Rules

- **A source sheet per client**, signed off each month and whenever a price or offer changes. A person still approves every claim in every ad. The signed sheet makes that check faster.
- **A chat or project per client**, with that client's sheet saved in it. Never mix two clients in one chat.
- **The same week for everyone.**
  - Monday: review last week, then find new ideas.
  - Tuesday: write and check, with the client's sign-off.
  - Wednesday: drafts built, and a named person publishes.
  - New ads skip their first Monday sort.
- **The same report shape:** the groups, a line on why each ad is there, the backend gap, any stop rule reached.
- **A naming pattern** such as idea_hook_format_date, for example `coffeeswap_secondcoffee_9x16_2026-12-08`.
- **A log of what each tool got wrong**, per client, so the next prompt says what to avoid.
- **Remove customers' names, emails and phone numbers** before pasting exports.

## Monday exports, per client, as CSV

- Meta: last 7 days by ad: spend, impressions, clicks, frequency, results, attribution setting.
- Google: last 7 days by campaign, plus the search terms report.
- LinkedIn: last 7 days by campaign and ad.
- Backend: orders by UTM source, leads and held demos for the same days.

## Saved instructions

Keep the prompts as saved instructions. Use one custom GPT in ChatGPT, one Project in Claude or one Gem in Gemini per client. Each holds the source sheet, the sort rules, the stop rules and the prompts for checking old values, claims, search terms, cost rises, the weekly sort and the audit.

Record sign-offs outside the chat, in one shared sheet: client, what was approved (sheet version, ad, budget), who signed and the date.

## Sign-off sheet

One row per client. The clients below are invented.

| Client | Sheet dated | Signed off by | Offer ending | Next review |
| --- | --- | --- | --- | --- |
| Matcha brand | 1 Dec | Founder | None | 1 Jan |
| Heating company | 1 Dec | Owner | $300 off ended 30 Nov | 1 Jan |
| Software company | 28 Nov | Head of marketing | Template offer paused | 28 Dec |

## The client report

Copy this and fill it in each week:

> Week of {date}. {One sentence with the main number.}
> Spend {amount}; results {platform count} ({backend count} in your system); cost per result {cost} against a target of {target}.
> Scale: {ideas, and why}. New hook: {ideas, and why}. Stopped: {ideas, and why}. Waiting a week: {ideas}.
> Stop rules reached: {none, or which}.
> Next week: {changes}. Needs your sign-off: {items}.

## Related pages

- [Weekly review and stop rules](weekly-review-and-stop-rules.md)
- [Audit an account already running](audit-an-account-already-running.md)
- [Checking claims](../method/checking-claims.md)

## Sources

Rules and report shape from the playbook Paid ads with AI, section "Running it across clients".
