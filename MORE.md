# Closer

**Twelve commands that run a small sales team: today's round on one page, leads found from public listings with the gap you fix, cold email drafted for your yes, follow-ups until a call is booked, the call on your calendar, a brief on the prospect, a coach during the call, the proposal and the contract, every email and call logged on one board, quiet deals won back and the month forecast.** Free and open source, for Claude and ChatGPT. Version 1.6.0.

No sign-up, no install and nothing sent to us.

`/closer` is the whole skill, so you don't need to remember the commands. Each command also works on its own, and
the table links each one's own instructions.

<!-- directory:start (written by scripts/sync.py) -->
| What it does | Ask for | Command | Its instructions |
| --- | --- | --- | --- |
| **Run today's sales round** | Today's sales round | `/closer-today` | [today](https://github.com/bmacbuilds/closer-skill/blob/v1.6.0/closer-today/SKILL.md) |
| **Log every email and call** | Log my emails and calls | `/closer-record-keeper` | [record-keeper](https://github.com/bmacbuilds/closer-skill/blob/v1.6.0/closer-record-keeper/SKILL.md) |
| **Find new leads and write the outreach** | Find me new leads | `/closer-prospector` | [prospector](https://github.com/bmacbuilds/closer-skill/blob/v1.6.0/closer-prospector/SKILL.md) |
| **Follow up until a call is booked** | Follow up with my leads | `/closer-follow-up` | [follow-up](https://github.com/bmacbuilds/closer-skill/blob/v1.6.0/closer-follow-up/SKILL.md) |
| **Coach me through a sales call** | Coach me on my sales call | `/closer-sales-coach` | [sales-coach](https://github.com/bmacbuilds/closer-skill/blob/v1.6.0/closer-sales-coach/SKILL.md) |
| **Write the contract** | Write the contract | `/closer-contract-writer` | [contract-writer](https://github.com/bmacbuilds/closer-skill/blob/v1.6.0/closer-contract-writer/SKILL.md) |
| **Research a prospect before the call** | Research this prospect before my call | `/closer-researcher` | [researcher](https://github.com/bmacbuilds/closer-skill/blob/v1.6.0/closer-researcher/SKILL.md) |
| **Put the call on my calendar** | Book the call | `/closer-scheduler` | [scheduler](https://github.com/bmacbuilds/closer-skill/blob/v1.6.0/closer-scheduler/SKILL.md) |
| **Keep every deal on one board** | Show me my pipeline | `/closer-pipeline` | [pipeline](https://github.com/bmacbuilds/closer-skill/blob/v1.6.0/closer-pipeline/SKILL.md) |
| **Write the proposal** | Write the proposal | `/closer-proposal-writer` | [proposal-writer](https://github.com/bmacbuilds/closer-skill/blob/v1.6.0/closer-proposal-writer/SKILL.md) |
| **Win back the deals that went quiet** | Win back my quiet deals | `/closer-win-back` | [win-back](https://github.com/bmacbuilds/closer-skill/blob/v1.6.0/closer-win-back/SKILL.md) |
| **Forecast what I will close** | What will I close this month? | `/closer-forecaster` | [forecaster](https://github.com/bmacbuilds/closer-skill/blob/v1.6.0/closer-forecaster/SKILL.md) |
<!-- directory:end -->

## Install, update and remove

To start without installing, you can share the link with Claude or ChatGPT: that way is tried in each on the day this
release is published. Install Closer to have `/closer` ready in Claude
Code, or keep it in the Claude app.

To hear about new versions, choose **Watch**, then **Custom**, then **Releases** at the top of
[the repository](https://github.com/bmacbuilds/closer-skill). A star helps other people find it.

<details>
<summary><b>Claude Code plugin</b></summary>

Type these two lines in Claude Code:

```text
/plugin marketplace add bmacbuilds/closer-skill
/plugin install closer@closer-skill
```

Then type `/closer`. If another skill already uses that name, type `/closer:closer` instead.

**Update:** `claude plugin update closer@closer-skill`. **Remove:**
`claude plugin uninstall closer@closer-skill`. Nothing you made with it is ever touched.

</details>

<details>
<summary><b>Install script (Mac, Linux, Windows)</b></summary>

**Mac or Linux.** Paste this into Terminal:

```bash
curl -fsSL https://raw.githubusercontent.com/bmacbuilds/closer-skill/v1.6.0/install.sh | bash
```

**Windows.** Paste this into PowerShell:

```powershell
irm https://raw.githubusercontent.com/bmacbuilds/closer-skill/v1.6.0/install.ps1 -OutFile "$env:TEMP\closer-install.ps1"; powershell -ExecutionPolicy Bypass -File "$env:TEMP\closer-install.ps1"
```

You can read the [Mac and Linux installer](https://github.com/bmacbuilds/closer-skill/blob/v1.6.0/install.sh) or the
[Windows installer](https://github.com/bmacbuilds/closer-skill/blob/v1.6.0/install.ps1) first. Each adds Closer's own folders to
your Claude Code skills and changes nothing else, and never replaces a skill that is not Closer without asking you.

Then open Claude Code and type `/closer`.

**Update** to this version, 1.6.0 (Mac or Linux):

```bash
curl -fsSL https://raw.githubusercontent.com/bmacbuilds/closer-skill/v1.6.0/install.sh | bash -s -- --update
```

On Windows, add ` -Update` to the end of the Windows install line.

**Another skill already uses `/closer`?** Install Closer as `/bmac-closer` instead:

```bash
curl -fsSL https://raw.githubusercontent.com/bmacbuilds/closer-skill/v1.6.0/install.sh | bash -s -- --name bmac-closer
```

On Windows, add ` -Name bmac-closer` to the end of the Windows install line.

**Remove it.** Nothing you made with it is ever touched.

```bash
curl -fsSL https://raw.githubusercontent.com/bmacbuilds/closer-skill/v1.6.0/uninstall.sh | bash
```

On Windows, run [uninstall.ps1](https://github.com/bmacbuilds/closer-skill/blob/v1.6.0/uninstall.ps1) the same way as the installer.

</details>

<details>
<summary><b>Copy the folders</b></summary>

```bash
git clone https://github.com/bmacbuilds/closer-skill.git
mkdir -p ~/.claude/skills && cp -R closer-skill/closer closer-skill/closer-* ~/.claude/skills/
```

To use it in one project only, copy the same folders into that project's `.claude/skills/` folder instead.

**Update:** copy them again from the newest release. **Remove:** delete the `closer` folders.

</details>

<details>
<summary><b>Keep it in the Claude app</b></summary>

Claude can't save a skill to your account by itself, so you add it once:

1. Download [closer.zip](https://github.com/bmacbuilds/closer-skill/releases/download/v1.6.0/closer.zip).
2. In Claude, open **Customize → Skills → Upload** and choose that file.

On a phone, you can instead start a new chat, paste that link, say "Download this and install it as a skill",
then tap Save. It does not update itself: to update it, do the same with the newest closer.zip. To remove it, delete
it in Claude's skill settings.

</details>

<details>
<summary><b>Keep it in ChatGPT</b></summary>

On a ChatGPT Business, Enterprise, Healthcare or Edu plan, ChatGPT takes the same closer.zip: open **Plugins**, the
**Skills** tab, then **Add → Upload from your computer**, and choose the file. ChatGPT checks it first; most skills
are ready right away. OpenAI does not offer skill uploads on Free, Plus or Pro yet ([OpenAI's page](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)): there,
paste this page's link into a new chat whenever you want Closer.

</details>

## The rules it follows

- **Nothing goes out without your yes.** Every email, follow-up, invite, proposal and contract is a draft until you
  approve that exact one: one yes per message, never "yes to all". Email goes out from your own inbox and invites from
  your own calendar, through your own connectors in your AI app. Set their send tools to "Needs approval", never
  "Always allow", so your AI app asks you again.
- **Cold email, done legally.** Every opening email has a real subject, your real name and business, your postal
  address and a plain way to opt out. In the UK, the EU and Canada, cold email to people needs a lawful basis or
  consent first: check before you email there. At most 50 new openings a day.
- **It stops.** At the first "no" it stops, everywhere, for good. Follow-ups stop the moment a call is booked, after 3
  follow-ups, or 30 days after the opening. One win-back per deal. An unsubscribe goes on a list no command will email.
- **Calls.** Tell everyone on the call that captions or notes are on; some places need everyone's consent to record.
  The coach reads captions as text, keeps no audio, shows its cards only to you, and never speaks on the call.
- **It never invents** a fact about a prospect, a number, a result, a client, a review or a deadline.
- **Public business information only.** A business's own website and public listings, never a person's private life
  and nothing behind a login.
- **Not legal or financial advice.** Contracts and proposals are templates: have a lawyer read your standard terms
  once. Forecasts are estimates.
- It asks before it installs anything, and says what and where.
- It stops only what it started.
- You create every account and key. It never types a password or a card.

## What it runs, sends and fetches

- **Runs:** in Claude Code, your AI runs the skill's small Python 3 helpers on the computer it works on: the board,
  the record keeper, the lead finder, the follow-ups, the sales coach, the contract and proposal writers, the
  researcher, the scheduler, the win-backs and the forecast. They need nothing installed but Python 3. To make a
  contract's PDF, the contract writer starts your own Chrome, hidden, with a profile made for that print and deleted
  after, and waits for it to finish; without Chrome, you print the page to PDF yourself. In a chat app, your AI does
  the same work in the conversation and says what it could not run.
- **Keeps:** everything it makes in a `closer/` folder in your working folder (the board is `closer/pipeline.json`),
  or in your chat where there are no files.
- **Sends:** nothing to us. Closer has no server, no account, no analytics and no tracking. What you type goes only
  to the AI app you use, as it always does.
- **Fetches:** when you start it from the link, your AI app opens this repository's files on GitHub. The
  install script downloads the release from GitHub. Two helpers read public web pages, only when you run them, and
  say who they are in each request: the lead finder reads one page of each business's own website, waiting between
  sites, and the researcher reads up to four pages of one business's website.
- **Email and calendar:** only through your own email and calendar connectors in your AI app, only after your yes.
  Closer itself sends nothing.
- **Your calls:** the coach reads the call's captions as text: a captions file, or Google Meet's own captions read off
  the page by Claude in Chrome, if you use it. It never clicks, unmutes or types in the meeting.

## Free and open source

Built by **[Brian MacDonald](https://github.com/bmacbuilds)**. [MIT license](https://github.com/bmacbuilds/closer-skill/blob/v1.6.0/LICENSE) · [Third-party notices](https://github.com/bmacbuilds/closer-skill/blob/v1.6.0/NOTICE)

Closer is free. Any usage limits or plan requirements are those of the AI app you use. This project is not
affiliated with Anthropic or OpenAI; Claude and ChatGPT are trademarks of their owners.

## More free skills

The same author's other free skills, each in its own repository, for Claude and ChatGPT unless it says otherwise.

- **[App Cloning](https://github.com/bmacbuilds/app-cloning-skill)**: Turns an idea, an app you like, or screenshots into a working, tested first version.
- **[Builder](https://github.com/bmacbuilds/builder-skill)**: Builds an AI agent for a real business, right in your Claude chat, tested on the business's own example.
- **[Founder](https://github.com/bmacbuilds/founder-skill)**: Tests a business before you launch it: a board, simulated buyers, pricing, a CFO and a business plan with a verdict.
- **[Funder](https://github.com/bmacbuilds/funder-skill)**: Takes a startup from idea to a funded round: market size, the model, the plan and deck, and investors ranked by fit.
- **[Instagram](https://github.com/bmacbuilds/instagram-skill)**: Runs your Instagram with you: reels, captions, carousels, stories, your week, comments and DMs. It writes; you post.
- **[LinkedIn](https://github.com/bmacbuilds/linkedin-skill)**: Runs your LinkedIn with you: posts in your own voice, comments, replies, your profile, carousels and DMs.
- **[Owner](https://github.com/bmacbuilds/owner-skill)**: Helps run a small business: cash and payroll, bills, invoices, the month-end close, leads, contracts and hiring; nothing sent without your yes.
- **[Reel Editor](https://github.com/bmacbuilds/reel-editor-skill)**: Turns a video of yourself talking into a finished vertical reel, with captions in your own words.
- **[Trader](https://github.com/bmacbuilds/trader-skill)**: Trading research and hypothetical planning in Claude Code, with paper orders only, never live. Not investment advice.
- **[YouTube](https://github.com/bmacbuilds/youtube-skill)**: Runs your channel with you: scripts with a scored hook, the title and thumbnail, an edit list, Shorts and chapters.
