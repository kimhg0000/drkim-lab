---
title: "Deep research in ChatGPT, used properly: the source list and the plan"
slug: deep-research-in-chatgpt
deck: "Search answers in seconds. Deep research reads for twenty minutes and hands back a cited report. Two controls decide whether that report is worth anything, and both come before the first search."
category: ai-workflows
date: 2026-12-14
image: assets/img/og-deep-research.png
hero: assets/img/fig-deep-research-entry.png
cover: assets/img/cover-deep-research.jpg
image_alt: "The official ChatGPT deep research page: a dropdown menu with 'Run deep research' selected, beside the four steps of the workflow"
cover_alt: "Illustration: a study by a tall window in late afternoon, a laptop, a bound report held by brass clips, a brass desk lamp and shelves of books"
tags: deep research, ChatGPT, research tools, prompt guide, AI workflows
---

Ask ChatGPT to look into something and you get a summary. Deep research behaves differently. It
writes a plan first, you are allowed to change that plan, it reads for a while, and it hands back a
report with citations you can open. The controls that decide whether the report is any good are easy
to miss, and almost all of them sit before the first search.

I went through OpenAI's help centre article, the deep research feature page, and the academy note that
compares search with deep research, all checked on 14 December 2026. The screenshots below are from
those pages. Where something is my own habit rather than documentation, I say so.

## Search answers a question. Deep research builds a case.

A normal search returns a short answer with links, usually in a few seconds. Deep research is
agentic: it plans, searches, judges the sources it finds, refines the queries and then writes. OpenAI
says a run typically takes five to thirty minutes and notifies you when the report is ready.

That difference is the whole product. It is also why the tool disappoints people who use it as a
faster search.

<table>
<thead><tr><th></th><th>Search</th><th>Deep research</th></tr></thead>
<tbody>
<tr><td>What you get</td><td>A short answer, a summary, links</td><td>A long report with a table of contents and citations</td></tr>
<tr><td>Time</td><td>Seconds</td><td>Five to thirty minutes</td></tr>
<tr><td>How it works</td><td>Fetches recent information and summarises</td><td>Plans a multi-step search, evaluates sources, refines, synthesises</td></tr>
<tr><td>Your control</td><td>Ask again</td><td>Edit the plan, interrupt the run, change the source list</td></tr>
<tr><td>Fits</td><td>A number, a date, a press release</td><td>A question with no single right answer</td></tr>
</tbody>
</table>

If the answer is urgent, use search. OpenAI's own note says the same: save deep research for depth and
thoroughness, and take the quick answer when time is short.

## Three ways to start one

You can type `/Deepresearch` directly into the prompt box. You can click the plus button, then choose
Deep research from the tools menu. Or you can pick Deep research from the sidebar. All three land in
the same place.

<figure>
  <img src="{{ROOT}}assets/img/fig-deep-research-entry.png" alt="The official ChatGPT deep research page: a dropdown menu with 'Run deep research' selected, and the four steps listed beside it" width="1192" height="583" loading="lazy">
  <figcaption>The official feature page, in English: the plus menu with Deep research selected, and the four steps of a run. Screenshot: chatgpt.com/features/deep-research.</figcaption>
</figure>

Availability is the first thing to check. Deep research depends on your plan and your country, and
the pricing page describes the allowance in words, not numbers: limited on Free and Go, expanded on
Plus, maximum on Pro. The in-product counter shows what is left, and on plans with a fixed allowance
it resets thirty days after the date you first used the feature, not on the first of the month.

The newest model runs deep research by default, and you can still pick a legacy model for a task if
you prefer one.

## The source list decides half the answer

By default, deep research reads the public web and any files you upload. That default is why a lot of
reports come back padded with blog posts and affiliate pages.

If your account shows **Sites** in the message box, open **Manage sites**, type a domain and press
Add. Several domains go in at once if you separate them with commas.

<figure>
  <img src="{{ROOT}}assets/img/fig-deep-research-sites.jpg" alt="The official Sites panel: a field labelled 'Add site URLs, separated by commas' with an Add button, and the 'Prioritize these sites, but allow full-web search' switch turned off" width="1120" height="356" loading="lazy">
  <figcaption>The Sites panel, from OpenAI's help centre. With the switch off, research stays inside the domains you added. Screenshot: help.openai.com.</figcaption>
</figure>

The switch underneath is the part people skip. Leave *Prioritize these sites, but allow full-web
search* off and the run is limited to the sites you listed. Turn it on and those sites get more weight
while ChatGPT keeps searching the rest of the web.

My habit, not documentation: keep three to six domains per project and leave the switch off. For a
market question that is the statistics office, one or two trade publications, and the company's own
filings. For a literature question it is two or three journal domains and a preprint server. If the
report still feels thin, turn the switch on for a second run rather than starting wide.

Files count as sources too. Upload a PDF and it is read alongside the web. Connected apps can supply
material as well, but the help centre is explicit about two limits: research uses the read actions of
an app and never its write actions, and provider permissions and workspace restrictions always win.

## Read the plan, then interrupt it

Send the prompt and ChatGPT proposes a research plan before it starts. This is the step worth slowing
down. A plan that is missing a section produces a report that is missing the same section, and no
amount of good writing hides the hole.

<figure>
  <img src="{{ROOT}}assets/img/fig-deep-research-plan.jpg" alt="Illustration: a hand annotating a typed research plan with a pencil, a brass ruler and a cup of coffee on a warm desk" width="1672" height="941" loading="lazy">
  <figcaption>Editing the plan before the run is cheaper than reading a report built around the wrong scope.</figcaption>
</figure>

You can change the plan before it runs, and if your question is vague, deep research may ask you
clarifying questions first. Once it is running you can watch progress in real time, interrupt it at
any point to narrow the focus, and change which sources it is allowed to read. Stopping a run that is
clearly going wrong costs you two minutes. Reading its output costs you twenty.

Four slots in the prompt do most of the work: the purpose, the scope, what to exclude, and the output
format. The next section has them written out.

## Four prompts that survive a real deadline

Swap the brackets, keep the shape. Each one exists because the plain version of the request produced
something I could not use.

### 1. A competitor and market scan for a meeting

```text
Purpose: I need to brief my team on the [market] in [country] before a meeting on [date].
Scope: The last two years only. Market size, the three to five main players, recent funding, and any regulatory change.
Exclude: Blog posts, community threads, and summary sites with no named author.
Output: One table by topic with a source link per row, then a five-line summary of what changed.
```

### 2. A literature scan you can defend

```text
Purpose: Summarise the last five years of research on [topic].
Scope: Peer-reviewed journal articles. For each, the sample, the measures, the analysis, and the main finding.
Exclude: Theses and preprints, and any second paper that reuses the same dataset.
Output: A comparison table, then three research questions the literature leaves open. Cite every claim.
```

### 3. A trend and reference sweep

```text
Purpose: Find the formats that worked in [field] over the last six months.
Scope: Official accounts, brand channels, and press coverage. Note the format, the length, and how the opening hooks the reader.
Exclude: Undisclosed ads and re-uploaded clips.
Output: A table of five examples with links, plus one line on why each one worked.
```

### 4. A purchase or policy decision

```text
Purpose: I am deciding whether to [buy / adopt] [thing]. Narrow the options to three.
Scope: Price, running costs, contract terms and exit terms. If the terms differ by country, say so per country.
Exclude: Reviews and community opinion. Use official price lists and terms only.
Output: A table, three scenarios, and the three risks I have not asked about yet.
```

The fourth one earns its place. Decisions that involve money do not get clearer by reading more
advertising.

## What comes back, and how to check it

You get a notification when the run finishes. The report opens full screen with three parts attached:
a table of contents for moving through a long document, a sources-used list, and an activity history
that shows how the research progressed.

You can download the report as Markdown, Word or PDF, share it, or keep refining it in the chat with
follow-up questions.

Two checks take a minute and catch most problems. Open two or three citations and read the sentence
they point to; the further a run goes, the easier it is for a claim to drift from its source. Then
skim the sources list for pages that exist to sell something. If those two look right, the report is
worth editing rather than rewriting.

## Limits, plans, and your data

Deep research is metered per task, and the counter in the product is the only reliable number. OpenAI
publishes access in words rather than counts, so treat the 2025 figures you find quoted online as
history. Availability also depends on the country in your account settings.

Privacy follows the conversation. The same retention and training settings apply, and deleting the
chat deletes the deep research output with it, subject to your workspace retention policy. In
Enterprise and Edu workspaces, admins control access by role, and a connected app appears as a source
only when it supports deep research and is available to that account. Deep research activity also
shows up in the Conversation API, which is the part a compliance team will ask about.

## Ten minutes, if you want to test this

Pick one open question, the kind where you would normally read five articles and still feel unsure.
Add three trusted domains in Sites and switch full-web search off. Let it propose a plan, cut one
section you do not need, then start it.

Five minutes in, interrupt it once and narrow the focus. That single move is the difference between
treating the tool as a slow search and using it as a research assistant.

When the report arrives, read the sources list before the report. That order tells you in thirty
seconds whether the next twenty minutes of reading is worth it.

## Sources

- OpenAI Help Center, "Deep research in ChatGPT" (updated December 2026). [help.openai.com](https://help.openai.com/en/articles/10500283-deep-research-in-chatgpt)
- OpenAI, "Deep research in ChatGPT" feature page. [chatgpt.com](https://chatgpt.com/features/deep-research/)
- OpenAI Academy, "Research with ChatGPT", 10 April 2026. [openai.com](https://openai.com/academy/search-and-deep-research/)
- OpenAI, "Introducing deep research", 2 February 2025, with the 10 February 2026 update on sources, progress tracking and interruption. [openai.com](https://openai.com/index/introducing-deep-research/)
- ChatGPT plans and pricing, deep research access by plan. [chatgpt.com](https://chatgpt.com/pricing/)
