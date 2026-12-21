---
title: "How to build a spreadsheet with Claude Sheets"
slug: claude-sheets-guide
deck: "Claude Sheets came out of beta on 17 December and is rolling out to Free. Ask in chat, keep editing in the cells yourself, and check the formula behind any number."
category: ai-workflows
date: 2026-12-21
image: assets/img/og-claude-sheets.jpg
hero: assets/img/fig-claude-sheets-hero.jpg
cover: assets/img/cover-claude-sheets.jpg
image_alt: "Anthropic's own screenshot of a Q1 recruiting tracker in Claude Sheets: role, colour-coded stage dropdowns such as Interview and Offer, a recruiter filter, and a Roles by stage bar chart on the right"
cover_alt: "A recruiting tracker inside Claude Sheets with colour-coded stage dropdowns, recruiter tags and a Roles by stage chart"
tags: AI workflows, Claude, Claude Sheets, spreadsheets, Anthropic
---

On 17 December 2026 Anthropic moved Claude Sheets out of beta and started rolling it out on
every plan, including Free. It had been on paid plans in beta since 10 November. The rollout is
staggered, so if you do not see it today, nothing is wrong with your account.

Claude Sheets is a spreadsheet that lives inside Claude. Ask for a tracker, a budget or a model in
any chat and Claude builds a sheet with tabs and formulas. You, your team and Claude edit the same
cells, and the formula stays in the cell, so you can check how any number was calculated.

The details below come from Anthropic's changelog, the Help Center guide and the pricing page, read
on 21 December 2026. The screenshots are Anthropic's own.

<figure>
  <img src="{{ROOT}}assets/img/fig-claude-sheets-hero.jpg" alt="A Q1 recruiting tracker in Claude Sheets: Role, Stage and Recruiter columns, stage values shown as coloured Interview, Offer, Screen and Sourcing dropdowns, a recruiter filter chip, and a Roles by stage bar chart beside the table" width="1600" height="900" loading="eager">
</figure>

## Ask in a chat, or from the Artifacts tab

Two ways in. Ask Claude for a sheet in any chat, or open the Artifacts tab and pick the Sheets tile.
The Help Center's examples of a chat request are:

- "Build a campaign tracker with owners, dates, and status."
- "Make a hiring budget by team and quarter."
- "Forecast next quarter from these deals and flag what's at risk."

From the Artifacts tab: go to Artifacts (if you see your library instead, open it and select
"Artifacts" if you see tabs), click "New" in the top right if there are no templates, select the
"Sheets" tile, then describe the sheet or start with a blank one.

The Help Center's tip: say what the sheet is for and what you want to track, and give Claude your
numbers if you already have them, so the sheet is built from your data rather than placeholders.

<figure>
  <img src="{{ROOT}}assets/img/fig-claude-sheets-changelog.jpg" alt="Anthropic's changelog page for Claude Sheets, dated 17 December 2026, with the recruiting tracker screenshot and the list of new features: Connected sheets, Dynamic sheets, Custom visuals and Walkthroughs" width="1600" height="1515" loading="lazy">
</figure>

Four features arrived with the general release. Connected sheets fill a tab from a connector and
refresh with a click instead of another export. Dynamic sheets add sliders to test scenarios and
trace any number back to its formula. Custom visuals draw a chart you describe on the grid.
Walkthroughs give a step-by-step tour of a large sheet from Claude. Pivot tables, filter views,
more functions and larger sheets came too, and Claude Data can now read data in Claude Sheets.

## Four prompts to copy

A monthly budget. Columns for budget, actual spend and the difference, with the difference as a
formula and overspends in red.

```text
Build a monthly budget sheet. Add columns for category, budget, actual spend, and difference, and
calculate the difference with a formula. Highlight any category that goes over budget in red.
```

A project tracker. A status dropdown, and overdue dates flagged.

```text
Build a project tracker with columns for task, owner, due date, and status (not started, in
progress, done). Make status a dropdown and highlight tasks whose due date has passed.
```

A graduate school application tracker.

```text
Build an application tracker with columns for programme, round, deadline, and status (preparing,
submitted, waiting, offer, rejected). Calculate the days remaining from today's date with a formula.
```

A scenario sheet with a slider.

```text
Build a subscription price scenario sheet. When I move the price increase slider, the monthly total
and the yearly total should update.
```

Dynamic sheets are one of the new general-release features, and the Help Center does not list which
plans include the sliders. If you do not see one, type different numbers into the input cell and
the model recalculates the same way.

## Ask Claude from inside the sheet

You do not have to go back to the chat for every change. If you can edit the sheet:

- **Write a formula in plain words.** Type `=` in a cell, describe the calculation, choose "Write
  this formula", then Keep or Discard. For something simple like `=sum B2 to B5`, the formula may
  appear straight away.
- **Fix an error.** Select the cell and choose "Fix with Claude".
- **Make a chart.** Select the data, choose "Insert chart", describe what you want, then "Make
  this chart".
- **Describe a rule.** Open "Conditional formatting", type a rule like "red if over budget", and
  choose "Write rules".
- **Describe a filter.** Right-click a cell in a table, choose "Filter", and type what to show,
  such as "overdue" or "top 10 by revenue".
- **Ask about a range.** Select cells and ask, like "Why is this total higher than last month?", or
  right-click and choose "Ask Claude".
- **Send a comment to Claude.** When you write a comment, make sure "Send to Claude" is checked.

<figure>
  <img src="{{ROOT}}assets/img/fig-claude-sheets-create.jpg" alt="The Create a sheet and Work in your sheet sections of Anthropic's Claude Sheets Help Center article, with the chat examples, the Artifacts tab steps, and the 350 functions note" width="1600" height="1848" loading="lazy">
</figure>

## Direct edits do not count against your allowance

Claude Sheets has more than 350 functions. When Claude does the work, it counts toward your plan's
usage limits; typing in cells, sorting and formatting yourself does not.

You can sort (right-click, then Custom sort for several columns), filter (this applies only to you;
save it as a view if you can edit the sheet), find and replace (Ctrl+H, or Cmd+Shift+H on a Mac),
set a cell type (dropdown, checkbox, date and time), freeze, group, move or resize rows and
columns, merge cells, format numbers as currency or percentages, and view a cell's history.
Recognised tables keep their header row in view as you scroll. Ctrl+/ (Cmd+/ on a Mac) shows the
full shortcut list.

## What Claude changed is outlined

Each edit Claude makes is outlined as it lands. When it finishes, a card says what changed; if it
offers "Undo", that reverts only that change. The card disappears a few seconds after you are back
in the sheet, or as soon as you work in the cells. After that, use version history: restoring an
earlier version also removes every edit made after it.

## Import, export and share

To bring data in: import a CSV, a Google Sheets file or an Excel file, start from a blank sheet, or
paste from Excel or Google Sheets. To take it elsewhere: export as .xlsx or CSV, or use "Send to"
for Google Sheets, Airtable, Smartsheet, monday.com or Asana (you may be asked to connect the tool
first).

Sheets start private. Under Share, people with "Can edit" access work in the same cells as you and
Claude. People outside your organisation cannot add comments. On Free, sharing is limited:
"Anyone with the link" works for docs, slides and sheets once your account is at least 30 days old,
and the link opens only for people signed in to Claude, view-only. Inviting specific people by
email with edit access is a beta on paid plans.

One privacy point about connected sheets: anyone who can open the sheet can see the data it has
loaded, even without access to the source app.

## What Free includes

Per the pricing page on 21 December 2026, Claude Sheets is on every plan from Free to Ultra, and
there is no separate charge for it. On Free, sheet work uses the same 5-hour and weekly usage
limits as the rest of Claude.

<figure>
  <img src="{{ROOT}}assets/img/fig-claude-sheets-pricing.jpg" alt="The Claude pricing comparison table: the Claude Sheets row shows a tick under Free, Pro, Max and Ultra, while Claude Code shows a cross under Free" width="1600" height="1186" loading="lazy">
</figure>

<table>
<thead><tr><th>Plan</th><th>Price</th></tr></thead>
<tbody>
<tr><td>Free</td><td>$0. 5-hour and weekly usage limits</td></tr>
<tr><td>Pro</td><td>$20 a month ($17 a month billed yearly)</td></tr>
<tr><td>Max</td><td>$100 a month. 5x Pro usage</td></tr>
<tr><td>Ultra</td><td>$200 a month. No 5-hour limit for verified accounts; 10x Pro weekly usage</td></tr>
<tr><td>Team</td><td>$25 per seat a month ($20 billed yearly)</td></tr>
</tbody>
</table>

## What it does not do yet

A sheet can hold up to one million filled cells. Bar, line and pie charts are available, along with
other chart types Claude can generate. There is no PDF export, and macros, VBA, Power Query, DAX
and print layout are not supported. Dashboards can use a sheet as a data source, but docs and
decks cannot. It runs on the web, the desktop app and the iPhone and Android apps.

<table>
<thead><tr><th>Item</th><th>Today</th></tr></thead>
<tbody>
<tr><td>Size</td><td>Up to 1 million filled cells per sheet</td></tr>
<tr><td>Export</td><td>.xlsx and CSV. No PDF export yet</td></tr>
<tr><td>Excel</td><td>No macros, VBA, Power Query, DAX or print layout</td></tr>
<tr><td>Connected sheets</td><td>Loads data from connected apps; refresh with a click</td></tr>
<tr><td>Live data</td><td>Dashboards can use a sheet as a source; docs and decks cannot</td></tr>
<tr><td>Platforms</td><td>Web, desktop, iPhone and Android</td></tr>
</tbody>
</table>

On Team plans Sheets is on by default. For most Enterprise organisations it turns on by default on
6 January 2027 unless an owner has saved a setting, and from 18 December an owner can choose "Keep
disabled" in Organization settings > Artifacts. It is off by default for organisations with
customer-managed encryption keys or organisation-wide zero data retention, is not available with a
HIPAA-ready configuration, and is not available in Claude Code.

## Keep the file in Excel when it has to stay there

Claude Sheets puts a spreadsheet inside Claude. Claude for Excel and Claude for Google Workspace
bring Claude to the files you already keep in those apps. Use Sheets for trackers, budgets, plans
and models that you build and update with Claude; if the file has to live in Excel or Google
Sheets, use the add-in there. You can also import a file into Claude Sheets and export it as .xlsx.

## Sources

- Anthropic Changelog, "Claude Sheets is now generally available", 17 December 2026. [claude.com](https://claude.com/changelog/claude-sheets-is-generally-available)
- Claude Help Center, "Get started with Claude Sheets" (Korean: "Claude Sheets 시작하기"), checked 21 December 2026. [support.claude.com](https://support.claude.com/en/articles/18324300-get-started-with-claude-sheets)
- Claude Help Center, "Share artifacts", checked 21 December 2026. [support.claude.com](https://support.claude.com/en/articles/9547008)
- Anthropic, "Introducing Claude Whiteboards, Claude Sheets, and Claude Data", 10 November 2026. [claude.com](https://claude.com/resources/articles/sheets-whiteboards-data)
- Claude, pricing page, checked 21 December 2026. [claude.com](https://claude.com/pricing)
