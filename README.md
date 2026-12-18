# Open Ad Audit

A free, open-source audit of any brand's ads, run in Claude Code: what it runs, what it has kept running longest, what its competitors
run that it doesn't, and what to make next.

This repo has two parts. The skill runs in Claude Code (or any agent that can read a skill and run Python).

1. **A skill** your coding agent runs: a full audit of a brand's ads and its competitors' ads, from the public Meta Ad
   Library, ending in a ranked fix list and three briefs.
2. **A knowledge base**: how to read an ad library, turn ads into a table, find the questions no ad answers, write copy
   for Meta, Google and LinkedIn, and check claims before anything spends. It works without the skill.

No API keys, no paid tools, no account. MIT licensed.

What a report opens with (an invented brand):

> **Verdict:** Lumen runs 3 ideas on Meta, all offer-led. Both competitors have kept a founder story running for over
> 90 days, and Lumen has none.
>
> **What to fix first:** 1. The 20% off ad's landing page doesn't show the 20% (ad 1000000000000001,
> `landing-pages.json`). 2. Make one founder-story ad; both competitors run one and keep paying for it. 3. Answer
> "which oil for frying?", the top question in Lumen's reviews, which no ad answers.

## The skill

| Step | What happens | Files |
| --- | --- | --- |
| First look | Reads the brand's site and three competitors' sites: the offer, the main claim, the proof, and which ad tags each site carries. No setup. | [tracking_check.py](skills/ad-audit/scripts/tracking_check.py), [tracking.md](skills/ad-audit/references/tracking.md) |
| Collect | Gives you one Meta Ad Library link per brand. You open each one, scroll and save the page (about three minutes a brand). The pages stay on your computer. | [collect_pack.py](skills/ad-audit/scripts/collect_pack.py), [parse_saved_library.py](skills/ad-audit/scripts/parse_saved_library.py), [collect.md](skills/ad-audit/references/collect.md) |
| Tag | Reads every ad and tags its angle, hook, offer, proof, call to action and format from a fixed list, so runs compare. | [tags.md](skills/ad-audit/references/tags.md) |
| Score | Days running per ad (a sign the advertiser keeps paying for it, not proof it works), the angle and offer mix, new ads in the last 30 days, and the longest-running ads. | [score_ads.py](skills/ad-audit/scripts/score_ads.py), [days running](knowledge/method/days-running-as-a-signal.md) |
| Compare | The angles, formats and offers each competitor runs that the brand doesn't, and the questions in its reviews and FAQ that no ad answers. | [questions no ad answers](knowledge/method/questions-no-ad-answers.md), [ideas that differ](knowledge/method/ideas-that-differ.md) |
| Landing pages | Checks that each ad's landing page carries the ad's offer, with prices as plain text. | [page_check.py](skills/ad-audit/scripts/page_check.py) |
| Fixes | A ranked fix list where every fix points to its evidence, then three briefs with Meta copy in the brand's own words. | [report.md](skills/ad-audit/references/report.md), [brief template](knowledge/templates/brief.md) |
| Rerun | Saves everything so next month's run shows new ads, stopped ads and angles that moved. | [score_ads.py --prev](skills/ad-audit/scripts/score_ads.py), [rerun log](knowledge/templates/rerun-log.csv) |

The whole run is [`skills/ad-audit/SKILL.md`](skills/ad-audit/SKILL.md); the Files column links what each step reads or runs. After the audit, open `ads/report.md` for the findings and fixes, and `ads/briefs/` for the briefs.

### Install (Claude Code)

```
/plugin marketplace add Mora-AI-Content-Studio/mora-plugins
/plugin install open-ad-audit@mora-ai
```

Then ask: "audit the ads for example.com and its competitors". Or type `/open-ad-audit:ad-audit`.

[mora-plugins](https://github.com/Mora-AI-Content-Studio/mora-plugins) is Mora AI's marketplace, with Mora's other
Claude plugins beside this one. This repository also works as a marketplace on its own
(`/plugin marketplace add Mora-AI-Content-Studio/open-ad-audit`, then `/plugin install open-ad-audit@mora-open`).
More about it on [mora-marketer.com/open-source](https://www.mora-marketer.com/open-source?utm_source=open-ad-audit&utm_medium=github&utm_content=install).

### Install (Codex, Cursor and other agents)

```bash
npx skills add Mora-AI-Content-Studio/open-ad-audit
```

The [skills installer](https://github.com/vercel-labs/skills) finds the agents on your machine; pass `-a codex` or
`-a cursor` to choose. Or clone this repo, point your agent at `skills/ad-audit/SKILL.md` and ask it to follow it. The helper
scripts need Python 3 and nothing else. Their tests: `python3 -I skills/ad-audit/scripts/tests/test_scripts.py`.

## The knowledge base

Everything in [`knowledge/`](knowledge/) works without the skill. Read it, copy it, use it for your clients.

| Folder                                                  | What's in it                                                                                                                                                                                                                |
| ------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [`knowledge/method/`](knowledge/method/README.md)       | Reading an ad in a library, ads into a table, days running as a signal, questions no ad answers, ideas that differ, checking claims                                                                                         |
| [`knowledge/playbooks/`](knowledge/playbooks/README.md) | The common findings checklist, copy for Meta, Google Search and LinkedIn, briefing a picture, the last check before spend, the weekly review and stop rules, auditing an account already running, running it across clients |
| [`knowledge/templates/`](knowledge/templates/)          | The ad table, a brief, a claim list and a rerun log                                                                                                                                                                         |

Start with the [common findings checklist](knowledge/playbooks/common-findings-checklist.md) if you only have an hour.

## What it doesn't do

It reads public ad libraries, so it never sees spend, reach, clicks or sales, for your ads or anyone else's. It
doesn't read your ad account, make the ads, run on a schedule, or collect from the libraries by itself: you save the
pages. If you want finished, on-brand ads and copy for Meta, Google and LinkedIn from an ad that works or one line, that's what [Mora AI](https://www.mora-marketer.com/?utm_source=open-ad-audit&utm_medium=github&utm_content=doesnt) does. The report ends
with one short note, labelled as an ad, that says Mora AI made this skill.

## Contributing

Issues and pull requests are welcome: better tags, new checks, playbooks, and fixes when an ad library changes its
page. Keep examples anonymised unless the brand has agreed to be named, and don't commit other brands' ad images.

## License

MIT
