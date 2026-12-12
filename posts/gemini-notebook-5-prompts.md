---
title: "Gemini Notebook (formerly NotebookLM): 5 Prompts That Actually Work"
slug: gemini-notebook-5-prompts
deck: "The rename is the least interesting part. Five prompt slots, five templates you can paste, and the Studio outputs actually worth exporting."
category: ai-workflows
date: 2026-12-11
image: assets/img/og-gemini-notebook.png
hero: assets/img/fig-gemini-three-panes.png
cover: assets/img/cover-gemini-notebook.jpg
image_alt: "Title card: Gemini Notebook, five prompts that actually work"
cover_alt: "Illustration: a researcher's desk in late afternoon light, with a laptop, tabbed papers, an open notebook and a mug"
tags: Gemini Notebook, NotebookLM, prompt guide, research tools, Google AI
---

NotebookLM has a new name. On 16 July 2026 Google renamed it **Gemini Notebook**, moved it to
`notebook.google.com`, and put it inside the Gemini app. The old address still works, it just
forwards you to the new one, and the help center now sits at `support.google.com/gemininotebook`.

The rename is the smallest part of the story. What matters is that the product kept the one rule
that makes it useful: it answers from the sources you gave it, and from nothing else. Everything
below is checked against Google's announcement posts, the help center, and the official demo video.
Where a detail comes from documentation rather than from my own use, I say so.

## The name changed. The job got wider.

The rename came with a widening of where the product lives. You can already open a notebook from
inside the Gemini app, and Google has announced the same for AI Mode in Search, which had not
shipped when this was written.

Everything else is intact. The source-bound answer, the citation numbers, the Studio panel, and the
notebooks you already built all survive the rename.

<table>
<thead><tr><th>What changed</th><th>What stayed the same</th></tr></thead>
<tbody>
<tr><td>Name: NotebookLM → Gemini Notebook</td><td>Answers only from your sources</td></tr>
<tr><td>URL: notebook.google.com</td><td>Three-pane layout</td></tr>
<tr><td>Available inside the Gemini app</td><td>Studio outputs and exports</td></tr>
<tr><td>Coming to AI Mode in Search</td><td>Free tier, now counted in compute</td></tr>
<tr><td>Help center: /gemininotebook</td><td>Existing notebooks, untouched</td></tr>
</tbody>
</table>

## Three panes: put, ask, pull

Open a notebook and you see sources on the left, chat in the middle, Studio on the right. Those
three panes are the whole product. You can ignore the rest of the menu for months.

<figure>
  <img src="{{ROOT}}assets/img/fig-gemini-three-panes.png" alt="Gemini Notebook open on a public notebook: the source list on the left, a chat question and answer in the middle, the Studio panel on the right" width="1276" height="572" loading="lazy">
  <figcaption>A public featured notebook from Google Research, opened in December 2026: sources left, chat in the middle, Studio right. The question in the chat was typed in to show the middle pane at work; the answer comes from that notebook's own 24 sources. Screenshot: Gemini Notebook.</figcaption>
</figure>

**Sources** takes PDF, Word, plain text, Markdown, CSV, PowerPoint, ePub, images, and audio files.
Google Docs, Sheets, Slides, public web pages, public YouTube videos, and pasted text all count as
sources too. A single source can hold 500,000 words, and an uploaded file can be 200 MB. A
DRM-locked PDF will not import, so unlock the file first.

Once you pass five sources, the panel groups them under topic labels automatically. Name your files
clearly before you upload them; you will be typing those names into prompts for the rest of the
project.

**Chat** answers in the middle pane, and every claim carries a small citation number. Click the
number and you land on the sentence it came from. This is the feature that separates the tool from
a general chatbot, and it is the one to try first.

**Studio** turns the same sources into something you can hand to another person: reports, data
tables, slides, infographics, comics, interactive sites, flashcards, audio overviews, and video
overviews.

<blockquote>One project, one notebook. Notebooks cannot see each other, so material you need to
compare belongs in a single notebook, not spread across four.</blockquote>

## The prompt is five slots

"Summarize these documents" is the reason people conclude the tool is vague. When you do not say
which source, in what role, at what length, and on what evidence, the model fills those blanks
itself, and it fills them differently every time.

Five slots fix it. Fill them once and the same source starts giving you answers you can use.

| Slot | What it decides | Example |
| --- | --- | --- |
| `[SOURCE]` | Which files the answer may use | The three attached papers, A, B and C |
| `[ROLE]` | Whose judgment the answer sounds like | A reviewer for an educational psychology journal |
| `[REQUEST]` | The one task you want done | Compare the designs and list the limitations they share |
| `[FORMAT]` | The shape of the answer | One table plus a five-sentence summary |
| `[GROUNDING]` | How claims attach to sources | A citation number after every claim |

Only the bracketed parts change between projects. The five labels stay.

```text
[SOURCE] Use only the three attached papers (files: A, B, C).
[ROLE] You are a reviewer for an educational psychology journal.
[REQUEST] Compare the research designs and list the limitations all three share and the points where they diverge.
[FORMAT] One table (columns: item, A, B, C) plus a five-sentence summary.
[GROUNDING] Put a citation number after every claim. If something is not in the three papers, write "not in sources".
```

That block fits a literature review, a meeting summary, and a report draft. Change the brackets, keep
the shape.

## Five prompts to keep

Copy these as they are and swap the file names. Each one exists because the plain version of the
request produced something unusable.

### 1. A comparison table across three papers

Building a comparison table is the slowest part of a literature review. Once it exists, the
introduction almost writes itself.

```text
Using only papers A, B, and C, build a comparison table.
Rows: research question, sample, measures, analysis, main findings, limitations.
Below the table, propose three research questions that all three papers leave open.
For each one, quote the sentence that shows the gap.
```

The last two lines are the point. Asking for the gap is what turns a summary into a research agenda.

### 2. A report draft in three turns

Ask for the finished document in one turn and the evidence gets mixed into the prose. Split it into
outline, draft, and audit, and you can see where the argument is thin.

```text
Turn 1: Propose an outline for a report from these sources. Give each section a title and the question it answers.
Turn 2: Write section 2 in 400 words. Add citation numbers and mark anything you inferred as "inference".
Turn 3: Flag the sentences in that draft with the weakest evidence, and say what kind of source would strengthen each one.
```

The flagged sentences from turn three are your reading list for tomorrow.

### 3. Decisions, tabled items, and actions from a meeting

Meeting notes are long, and decisions are buried between small talk. Three columns fix that in about
a minute.

```text
Split this meeting transcript into decisions made, items tabled, and next actions.
For each action, copy the owner and the due date exactly as written; if a field is empty, write "unassigned".
Then list only the five action items that belong to me.
```

Rows with "unassigned" are the questions to raise at the next meeting.

### 4. Audio overview instructions

You can set the format, the language, and a custom instruction before the audio is generated. Use the
instruction to name the listener and to decide how it ends.

```text
Deep dive, two hosts, in English.
The listener is a manager who has never read this literature.
Define each technical term in one sentence the first time it appears.
Spend the last two minutes on three things the listener should do this week.
```

If you want it shorter, change the format to Brief rather than trimming the length afterwards.

### 5. Slides and a script

Turning a source set into slides takes an afternoon. Turning it into slides plus speaker notes takes
about ten minutes.

```text
Build a 10-slide deck for a 15-minute talk from these sources.
Slide 1 states the problem, slide 2 the conclusion, slides 3 to 8 the evidence, slide 9 the limits, slide 10 next steps.
For each slide, write a 30-second script in the notes.
```

Export the deck as PDF or PPTX from Studio, and keep the script as a note. The night before the talk,
you read the note instead of rebuilding the talk.

## What Studio hands you

Studio is the reason the tool earns its place in a workflow. As of December 2026 it produces the
following, with the caveat that export formats differ by type.

| Output | Use it for | Export |
| --- | --- | --- |
| Report | Briefings, structured documents | Docs, Sheets |
| Data table | Comparisons, budgets, experiment results | Sheets |
| Slides | Talks, teaching | PDF, PPTX |
| Infographic | A one-page summary | PNG |
| Comic | Explaining a concept as a story | View in web and app |
| Interactive site | Timelines, dashboards | Opens in a new tab, shareable link |
| Flashcards and quizzes | Exam preparation | Review in web and app |
| Audio overview | Listening on a commute | Audio file download |
| Video overview | A 60-second summary | File download |

Two of these have conditions. Interactive reports and sites open only in a browser, and some of that
content is restricted to users 18 and over. A data table exported to Sheets arrives with the table on
the first tab and the citations on the second, which is genuinely useful when someone asks where a
number came from.

You can also type `make me a site` in chat and get the sources rendered as an interactive page. It is
the fastest way to let a reader click through a timeline.

Comics arrived on 8 December 2026: choose the style, language, format, and length, and Nano Banana 3
draws it.

## Choose the audio format before you generate

The default is Deep Dive, two hosts talking at length. It is the right choice for a long report and
the wrong choice for a walk to the station.

<figure>
  <img src="{{ROOT}}assets/img/fig-gemini-commute.jpg" alt="Illustration of a passenger in a wool coat by a train window, listening through over-ear headphones with her eyes closed" width="1672" height="941" loading="lazy">
  <figcaption>Brief is the format for this ride: one host, two minutes, the core only. Format, language and instruction are all set before the audio is generated.</figcaption>
</figure>

- **Deep dive**: two hosts connect the material across the source set. Best for several papers at once.
- **Brief**: one host, two minutes, the core only. Built for the ten minutes before a meeting.
- **Critique**: a constructive read of an essay or a design document. Use it as a review before submission.
- **Debate**: two positions argued against each other. Good for topics where the sources disagree.

Audio supports more than 80 output languages, and the language is a setting, so check it before the
first generation rather than regenerating afterwards. The conversational mode, where you interrupt a
host to ask a question, works in English only and opens only on newly generated audio.

## How far the free tier goes, and what happens to your files

A free account gets 100 notebooks and 50 sources per notebook, with the same 500,000 words per source
and 200 MB per file. Personal accounts now count chat and generation limits in compute rather than in
runs: the counter refills every five hours, with a separate weekly cap on top. You can see what is
left under usage in the settings menu, and the chat pane shows when your allowance resets.

Paid plans raise the limits by roughly two, four, and more times for Google AI Plus, Pro, and Ultra,
and the per-notebook source ceiling to 100, 300, and 500.

Work and school accounts are different: they are metered per feature, per day, and a personal
subscription does not raise the ceiling on a work account.

On privacy, Google's documentation says your material is not used to train models unless you leave
feedback, and that work and school accounts are excluded from training even when you do. New
notebooks are private; sharing is per person or by link, your choice.

## Ten minutes, if you want to test this

Make one notebook. Add two sources: two papers, or two meeting transcripts. Paste the five-slot
template above, change the brackets, and ask one question.

Then click a citation number. Following a claim back to the exact sentence is the moment the tool
stops being a novelty.

Finally generate one Studio output, either an audio overview or a report. If the five slots are
already a habit, the time you save is not in the reading. It is in the sorting.

## Sources

- Google, "NotebookLM is now Gemini Notebook", 16 July 2026. [blog.google](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/)
- Google, "Do better research with NotebookLM", 8 June 2026, updated 16 July 2026. [blog.google](https://blog.google/innovation-and-ai/products/notebooklm/better-research-notebooklm/)
- Google, "Raising the bar on quality in Gemini Notebook", 9 December 2026. [blog.google](https://blog.google/innovation-and-ai/products/gemini-notebook/better-quality-speed-gemini-notebook/)
- Google, "Create comics with Gemini Notebook", 8 December 2026. [blog.google](https://blog.google/innovation-and-ai/products/gemini-notebook/comic/)
- Google, "Transform notes, research, and sources into interactive sites", 16 November 2026. [blog.google](https://blog.google/innovation-and-ai/products/gemini-notebook/interactive-sites/)
- Gemini Notebook Help, "Plans and limits" [support.google.com](https://support.google.com/gemininotebook/answer/16213268)
- Gemini Notebook Help, "Manage usage limits" [support.google.com](https://support.google.com/gemininotebook/answer/17670842)
- Gemini Notebook Help, "Audio overviews" [support.google.com](https://support.google.com/gemininotebook/answer/16212820)
