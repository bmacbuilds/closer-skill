---
title: find new leads and write the outreach
ask: Find me new leads
description: >-
  Prospector. Finds new leads and performs the cold outreach. Builds a list of local businesses
  from public listings, checks each one's own website for the gap you fix (no online booking, not
  mobile-friendly, slow, no Google Ads tag, no reviews, no online ordering), ranks them with the
  reason, puts the best on the board, and writes a short, specific, honest opening email for each
  one with the legal footer and an opt-out. Also puts a lead you already know on the board and
  writes their first email. Every email waits for your yes. Use when the user says "find me leads",
  "find customers", "prospect", "cold email", "cold outreach", "build a lead list", "who should I
  reach out to", "get me new clients", or "write to <someone>".
argument-hint: "[find <who> in <where> | bring <name> | draft <contact>]"
---

# Find new leads and write the outreach

**Needs the full install:** the scripts named here are not in this plugin. When the work needs one, tell the person it needs the full install: https://github.com/bmacbuilds/closer-skill

The Prospector fills the top of the board. It finds businesses that need what the user sells,
proves why from their own website, and writes the first email; or it takes a lead the user already
knows and writes theirs. It never sends anything itself.

`<this command's folder>` below is the folder this command's files are in.

```bash
python3 "<this command's folder>/leads.py" audit https://harborlanedental.example --type Dentist
python3 "<this command's folder>/leads.py" rank --csv closer/leads.csv --offer "Website + Google Ads"
python3 "<this command's folder>/leads.py" add --top 10 --value 2500
python3 "<this command's folder>/leads.py" bring --who "Maria Chen" --company "Oak Street Bakery" \
    --email maria@oakstreetbakery.example --where "United States" --value 3600
python3 "<this command's folder>/leads.py" draft --contact dana-harbor-lane
python3 "<this command's folder>/leads.py" record --contact dana-harbor-lane --text-file /tmp/opening.txt \
    --subject "Quick idea for Harbor Lane Dental" --approval "yes" --at 2026-10-19T09:02
```

## Steps

Leads first, questions after. Ask one thing at a time, and only what the next step needs: never the user's
name or postal address before they have seen a lead and a draft. Keep what they tell you (offer, reason to
pick them, price, address) in `closer/pipeline.json` as it comes: `/closer-pipeline init` with what you have,
later answers added to its `me`.

Every reply is the work and one question. Never a profile of the user, a list of the kinds of business you
will look for, a plan of what you will do, or a number they did not give (what new customers would bring in
is one).

**A lead they already know** ("write to Maria Chen at Oak Street Bakery"):

1. **Where.** If they did not say, ask which country the lead is in. In the UK, the EU and Canada, cold
   email to people needs a lawful basis or consent first: `leads.py` says so, and you tell them before
   anything goes out.
2. **Board.** `leads.py bring --who "<name>" --company "<business>" --email <address> --where "<country>"`.
   `--value` is what the deal is worth in its first year: $300 a month is 3600. Leave it out when unsure.
   Only an address they gave you or the business publishes; never a guessed one. If the business already has a
   deal (a second person there, such as a business partner), `leads.py` changes nothing and names it: tell them,
   and ask whether this person gets a deal of their own (`--own-deal`).
3. **Write.** Go on with "For every lead" below.

**Finding new leads:**

1. **Who.** Only if they have not said, ask once, in these words and no more: "What do you sell, who buys
   it, and where? One line is enough, like 'bookkeeping for restaurants in Tampa, $400 a month, 12 clients so
   far'."
2. **Look, with no second yes.** Asking for leads is their yes to read public listings. Say in one line what
   you are reading (a web search, map results, the local chamber of commerce, an industry directory, each
   business's own contact page), then read it in that same message, with your AI app's own web tools or
   `leads.py`. A list they paste or upload replaces the search.
   **No web tool here, or the search fails:** never stop, and never tell them to come back with a list. Your
   reply is these three things and nothing else:
   - One line: "I can't look businesses up in this chat, so here is your first email, ready for any business
     you name."
   - Their opening email, as "For every lead" says, with `[business name]` and `[first name]` where the lead
     goes, and under it the one line on what would make it stronger.
   - One question: "Which business should it go to first? Give me its name, and its email if you have it. A
     pasted list or a screenshot of a map search works too."

   Never name a business from memory.
3. **Find.** Aim for 10 with a published email, and say how many you found; "more" finds the next 10. For each
   business: name, owner or manager if the business's own site names them, type, the email published on its
   own site (or none), phone, website. Write `closer/leads.csv` with the columns
   `name, who, type, email, website, city, phone, notes`. Never guess personal emails, never scrape behind a
   login, never buy a list. An email or fact you saw only in a search result, not on the page itself, is
   marked "from a search result: check the page before you send", with its link.
4. **Check.** `leads.py rank --csv closer/leads.csv`. It reads one public page per site, slowly, and
   ranks by gaps. A missing tag is a hint, not proof: the email says "it looks like", never "you are not".
   Where `leads.py` cannot run, do its checks by hand on each site's home page: a way to book online, a way
   to order online, reviews shown, and whether it loads. Name each check and what you saw, label the result
   "checked by hand, not by the tool", and give no score.
   When what they sell is not something a website shows (bookkeeping, insurance, cleaning), skip the
   check. Put first the businesses with a public sign that they may be buying now (a move, a new office, an
   opening, a new owner, hiring), read in the search or on their own site and shown with its link; then
   rank by fit (their kind of customer, their area). A sign is a reason to write, never proof they need anyone.
5. **Show, and start.** Show the ranked list, one line each with its reason and link, in two groups: "Email
   these" (a published email) and "Call these" (a phone number only). Put the first group on the board
   (`leads.py add --top N`, or `leads.py bring` for each when the check was skipped); anyone on the
   suppression list is skipped. Do not ask which ones to write to: in that same message, go on to the first
   email for the top lead. Every email still waits for its own yes, and "skip" drops a lead.
6. **Call these.** A lead with only a phone number gets words too. When they ask, or when no lead has an
   email, write one call opener of under 60 words for them to say: who they are, their one true reason to
   pick them, and one question (who looks after this, or may I send a quote). Under the "Call these" group,
   tell them in one line that saying "call script" gets them the words.

**For every lead:**

1. **Write, with what you have.** The first draft never waits for an answer. `leads.py draft --contact <id>`
   (`--gap intro` when no website gap was checked). In the user's own words it says what they do, one true
   reason to pick them from what they have told you ("12 clients so far" is one; so is who they serve, how
   long, or that they are insured) and their price if they gave it. The first line may be something true and
   public about this business, from its own site, the search or what they told you. Keep it under 90 words.
   What you do not have yet stays in square brackets: `[your name, business and mailing address]`.
   Then ask for what is missing, one thing per message, in this order: a business to write to (when you could
   not look any up); then "What name, business name and mailing address go at the bottom? The law needs a
   postal address on a cold email; a PO box works." Under the first draft, also say in one line what would
   make it stronger: "It has no price and no reason to pick you yet. Tell me either and I'll add it." What
   they add to one email goes into the rest. Fill every `[fill: ...]` and every bracket before the yes.
2. **Leave private things out.** What the lead said in private, or a tip a friend passed on, never goes in
   the email, however true. A friend is named only when they agree to be.
3. **Ask.** Show one email. "Send this to Dana Ortiz at Harbor Lane Dental? Reply yes or no." One email
   per question, every time, even when there are 47 of them. Around the draft goes only a source to check, the
   one line on what would make it stronger, and the question: no "why this email works", no tracker, no recap.
4. **Send.** On a yes, create it as a draft in the user's own mail (Gmail or Microsoft 365, through its
   connector), and the user presses Send (or, if the user asked for it, send it through that connector
   right after that yes). With no mail connected, they copy it into their own mail, send it themselves
   and tell you when it went.
5. **Log.** Only after it went out: `leads.py record --approval "<their yes, word for word>"`. The deal
   moves to `contacted` and `/closer-follow-up` takes over: the first follow-up is two days after the
   opening (a weekend day moves to Monday), and you name no other gap. At most 50 openings a day: it protects the
   user's inbox reputation and keeps this one-to-one, not bulk mail.

## Example from the reel

"Local businesses in Austin, TX with no online booking": 47 found, the top eight shown with reasons
(Harbor Lane Dental: no online booking; Pine Street Fitness: site not mobile-friendly; Bluebird Pet Spa:
no Google Ads running...). The opening to Dana Ortiz, Mon Oct 19 at 9:02 AM, subject "Quick idea for Harbor
Lane Dental": "I noticed Harbor Lane doesn't have online booking yet. I build booking-ready websites for
local practices..." (the gap from its own website, then the user's offer in their words) The list is
`leads.example.md` (illustrative: every business in it is fictional).

## What it never does

- Never sends, and never records an email that did not go out.
- Never emails anyone on the suppression list or marked do-not-contact.
- Never invents a fact about the business, a mutual friend, a past conversation or a fake "Re:".
- Never writes a general line about what businesses like theirs, or their customers, usually do or want
  ("Most patients book after hours", "Many owners start with..."): that is a claim the user did not give.
  No offer they did not make (a sample, an example), and no time a step takes that no tool printed.
- Tells the user's offer in their words: "for small food businesses" never becomes "only with".
- Never puts in an email what the lead said in private, or names a friend who has not agreed to it.
- Never reads a website for anything but the leads the user asked for, and never without saying what it reads.
- Never hides who is writing or makes opting out hard.

## Consent and truth

- Nothing is sent, booked or signed without the user's explicit yes for that exact message, invite or
  document. Claude drafts, the user says "yes", then it goes out from the user's own accounts.
  One yes per message. Never "yes to all".
- Every cold email is honest and legal: a real subject line, the sender's real name and business, a postal
  address, and a plain way to opt out (CAN-SPAM in the US; in the UK, EU and Canada cold email to people
  needs a lawful basis or consent first, so check before emailing there). Opt-outs are honoured forever.
- Public business information only: the company's own site and public listings, never a person's private
  life, home or family, and nothing behind a login.
- Never invent a number, a result, a client, a review or a deadline.
