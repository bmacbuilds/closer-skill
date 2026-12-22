---
title: run today's sales round
ask: Today's sales round
description: >-
  Closer Today. Each morning: who is due a follow-up, who replied and is waiting on you, which lost deals are ready
  for a win-back, and today's calls, each email drafted in full on one page, Closer Today, with the last 8 days
  below. Every email still goes out on its own yes, from your own mail. Use when the user says "today's sales
  round", "what do I do today", "Closer Today", "who do I email today", or every morning.
argument-hint: "[round | page]"
---

# Today's sales round

**Needs the full install:** the scripts named here are not in this plugin. When the work needs one, tell the person it needs the full install: https://github.com/bmacbuilds/closer-skill

One round a day, on one page. The helper is `today.py`, beside this file, with nothing installed. It decides
nothing itself: who is due comes from `/closer-follow-up`'s and `/closer-win-back`'s own rules, read from
`closer/pipeline.json`. It never sends and never records a send.
Say nothing about tools, approvals or checks that did not run: do the check by hand and label it.

## 1. Who is due today

**An empty board is day one, not an error.** With no `closer/pipeline.json` and no earlier Closer work in this
conversation, run nothing and report no failure, no missing file and no folder. Say only "Nobody is on your sales
board yet, so nothing is due today." Then ask one question, **Where would you like to start?**, with these choices:
1. Find new customers and write the first email; 2. Follow up with the people I have emailed. Do that work here.

Run `/closer-record-keeper` sync first where their mail is connected, so replies are on the board. Then:

`python3 "<this command's folder>/today.py" round`

It prints today's follow-ups (each with its number of 3), the replies they owe (with their words), the lost deals
ready for a win-back (with why), and today's calls, then a line of counts. Say those counts as it printed them.
Nothing due: say so, and that the page shows the last 8 days.

## 2. Draft each one

Ask one thing per message and wait for the answer: first any follow-up 2's new, true thing, then (at the first
round) the page question, then each email's yes. A message never carries a second question, and never an "or
should I..." choice.

- **Follow-ups:** `followup.py draft` for each, as `/closer-follow-up` says. Fill every `[fill: ...]` from what
  they told you; a follow-up 2 needs its one new, true thing.
- **Replies they owe:** write the reply to their words, as `/closer-follow-up` says (a time they gave goes to
  `/closer-scheduler`).
- **Win-backs:** `winback.py draft` for each, as `/closer-win-back` says.

Write the drafts as `closer/today/today.json`, `[{kind: "followup" | "reply" | "winback", contact_id, who, company,
email, subject, text, their_words, label}]` (`label` such as "follow-up 2 of 3"), then
`python3 "<this command's folder>/today.py" add closer/today/today.json`. It refuses a draft that is empty or still
has a `[fill: ...]`.

## 3. The page

`python3 "<this command's folder>/today.py" page` builds `closer/Closer Today.html`: To send (each email in full,
Copy email and Open email side by side, a check box for their own mark), Calls today, Sent, and the last 8 days.
An item moves to Sent only when the pipeline has that send: the page reads it, so it is never marked by hand.

| Where they are | The page |
|---|---|
| An app that can publish a page and update it by its link | Ask once, at the first round: "Want Closer Today as a private page you can open on your phone, updated each time?" Only on that yes, publish it, private, titled "Closer Today", and keep its link in `closer/today/page.txt`; later rounds publish to that same link. Without that yes, the file. |
| An app that can run code but not publish pages | The file. |
| A chat with no code | Today's list in the chat as the page would show it. |

## 4. Sending, one at a time

Then take them one by one, as `/closer-follow-up` does: show one draft and ask "Send this follow-up to Dana? Reply
yes or no." One message per question, one yes per email, never "yes to all". On a yes, it goes from their own mail
(a draft in the same thread through their mail connector, or they copy it and send it themselves and tell you
when it went), then `followup.py record` or `winback.py record` with their yes, word for word. "Just now" is
recorded as it is, with no `--at`; ask the time only when they say it went earlier. Build the page
again after each one, so it moves to Sent.

**Every morning, on its own.** Where their app runs scheduled tasks, offer once to set one up: a weekday task that
runs the round and the page. A scheduled run lists and drafts only; it never sends, because nobody is there to say
yes. Set it up only on their yes.

## Where the files are, word for word

When you name a file you made (the page, `closer/today/today.json`), unless you know it is on their own
computer, name the file first, then say where it is: "I saved the page as `closer/Closer Today.html`. It may not
be on your computer. To keep it, download it if your app offers that, or copy the text: I can show it here in
full." Give the folder by its short name, never a long path. Say "It is on a cloud computer, not on yours" only
when you know it is one: a folder under `/tmp`, or one you cannot place, always gets "may not be on your
computer". Say it the first time you make a file in a conversation, and again when you hand the finished work
over. In between, the file's name is enough.

## Never

- Never send, and never record a send, without their yes to that one email.
- Never mark anything sent on the page by hand: the pipeline says what went.
- Never draft for anyone the follow-up or win-back rules stop (a no, do not contact, 3 follow-ups, 30 days).
- Never add a number, a date or a result that a tool did not print or they did not tell you.
