---
title: write the proposal
ask: Write the proposal
description: >-
  Proposal Writer. Turns the call into a priced proposal the same day. Uses the prospect's own words
  from the call notes and replies, lays out what you will do, gives two or three clearly priced
  options (a full build, a monthly plan) with first-year totals, says what it pays back in one true
  line, recommends one, and ends with a single next step. Drafts the email; it goes out on your yes.
  Use when the user says "write a proposal", "send pricing", "put together a quote", "they asked for
  prices", "send options", or after a good call.
argument-hint: "<deal>"
---

# Write the proposal

**Needs the full install:** the scripts named here are not in this plugin. When the work needs one, tell the person it needs the full install: https://github.com/bmacbuilds/closer-skill

A proposal that arrives the same afternoon, in the customer's own words, with a clear price and one
recommended option, gets signed. One that arrives next week with five options does not.

`<this command's folder>` below is the folder this command's files are in.
Say nothing about tools, approvals or checks that did not run: do the check by hand and label it.

```bash
python3 "<this command's folder>/proposal.py" draft --deal bluebird-ads \
    --options "<this command's folder>/options.example.json" --today 2026-10-29
python3 "<this command's folder>/proposal.py" record --deal bluebird-ads --approval "yes" --at 2026-10-29T16:00
```

## Steps

1. Read the deal's history (`/closer-record-keeper timeline`) and the call notes in `closer/calls/`.
2. Write the options file: 1 to 3 options, each `{"name", "setup", "monthly", "includes", "recommended"}`.
   Prices come from the user, never from you. Recommend one at most. A figure you work out and call "about"
   is a round one: "about $1,700 a month", never "about $1,698.67 a month".
3. `proposal.py draft`. It writes `closer/proposals/<company>.md` with their words, an options table with
   first-year totals, the payback line from `me.value_line`, a next step and a 14-day valid-until date.
4. Fill every `[Claude: ...]`: "What we'll do" in 3 to 5 plain lines with dates. Use their words for
   their problem. `record` refuses while any placeholder is left.
5. Show it. Ask: "Send this proposal to Priya? Reply yes or no."
6. On a yes: a draft with the proposal (pasted in, or attached as a PDF) in the user's own mail (Gmail or
   Microsoft 365, through its connector), which the user sends (or sent through that connector right after that
   yes). With no mail connected, they copy it into their own mail, send it themselves and tell you when it went.
   Then `proposal.py record --approval "<their yes>"`.
7. When they pick an option, `/closer-contract-writer`.

## Example

Priya Shah at Bluebird Pet Spa replied, "Maybe! Can you send me prices?" The proposal opens with that line,
then two options from `options.example.json`: Full build, $2,500 setup, $2,500 in the first year; Monthly
plan (recommended), $399/month, $4,788 in the first year, no setup fee, cancel anytime. It closes with
"Reply with the option you want and I'll send the agreement the same day." (Illustrative: Bluebird Pet Spa
is fictional.)

## What it never does

- Never invents a price, a discount, a result or a client story.
- Never sends without the user's yes for that exact proposal.
- Never gives more than 3 options or hides a fee.

## Consent and truth

- Nothing is sent, booked or signed without the user's explicit yes for that exact message, invite or
  document. Claude drafts, the user says "yes", then it goes out from the user's own accounts.
  One yes per message. Never "yes to all".
- Proposals are templates, not legal or financial advice.
- Never invent a number, a result, a client, a review or a deadline. Fill in only what is true and ask when
  something is missing.
