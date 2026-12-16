---
title: "The Gemini agent tab, used properly: the morning brief and the Activity panel"
slug: gemini-agent-tab
deck: "Google's new agent keeps one thread all day and works in the background. Two things decide whether it helps you: the setup that switches the morning brief on, and the Activity panel where you approve what it does."
category: ai-workflows
date: 2026-12-16
image: assets/img/og-gemini-agent.jpg
hero: assets/img/fig-gemini-agent-brief.jpg
cover: assets/img/cover-gemini-agent.jpg
image_alt: "The official Gemini demo: a morning brief in the agent thread asking whether to draft a confirmation email and add a calendar event, answered with 'yes'"
cover_alt: "Illustration: a phone on a brass stand on a morning desk, an open notebook with a schedule sketch, a coffee cup and a window with city rooftops"
tags: Gemini agent, Google Gemini, AI assistant, prompt guide, AI workflows
---

Google shipped a new Gemini agent on 14 December 2026, and unlike most AI announcements this one
starts with a list of countries: the United States, Canada, Australia, and South Korea. It is free,
it needs an account holder who is 18 or over, and the UK and the EEA are explicitly excluded for now.
If you are in London or Berlin, that is the whole story for the moment. If you are in Seoul, Toronto,
Sydney, or anywhere in the US, you can open the app today and use it.

What follows is the part that is easy to miss in the launch posts. The agent is not a better chat box;
it is a single thread that persists across your day and a background worker that asks permission
before it touches anything that other people can see. Almost every complaint I have seen about it
comes from skipping the setup, and almost every surprise comes from the permission buttons.

I read Google's announcement, the Korean version Google published the same day, the Gemini Apps help
centre article on the agent, and the release notes, all checked on 16 December 2026. The screenshots
below are frames from Google's own demo footage, so the interface is the real one, in English.

## One thread, and no model picker

Until this release, delegating work in Gemini meant switching to Tasks, and every task opened its own
thread. The agent tab changes that. Quick questions, plans that run over days, and jobs running in the
background now share one conversation, and that conversation syncs across the devices you are signed
in on. You can start something on your phone and pick it up on the web or the Mac app.

There is no model menu in that thread. Google's help centre says it uses Gemini 4 Hydrogen and adjusts
how much reasoning to spend by itself: fast answers for simple questions, more time for multi-step
work. For most people that is an improvement, because the model choice was never the interesting
decision. If you do want to pick a model, your ordinary chats are still there and still behave the way
they did.

That is the trade to understand before you start. The agent thread is for the day's traffic. When you
want to think hard about one thing, open a separate chat, and keep the agent for the errands.

## The morning brief only arrives if five switches are on

The headline feature is a briefing that appears in the thread each morning, built from your inbox and
your calendar: top priorities, clashing appointments, and the updates worth knowing before you start.
The help centre adds weather to that list. It also lists the conditions, and every one of them is
required.

- You are 18 or over.
- You are signed in with a personal Google Account. Work, school, and supervised accounts are out.
- History is turned on.
- Tasks in Gemini are turned on.
- Google Workspace is connected through Personal Intelligence.

Setup is a one-time flow. Open gemini.google.com, or the Mac or Windows app, choose Agent in the
sidebar, and follow the prompts. If you choose "Not now" on the Workspace connection, the thread stays
read-only until you finish, which is a tidy way of saying the agent will not be able to read the mail
it is supposed to summarise.

Changing what you get briefed on does not need a settings page. You say it in the thread, in your own
words, and the next brief adjusts. The fourth prompt below is the one I use.

<figure>
  <img src="{{ROOT}}assets/img/fig-gemini-agent-brief.jpg" alt="Google's demo of the Gemini agent morning brief: a greeting, the school trip confirmation that needs an answer, an offer to draft the email and add a calendar event, and a 'yes' reply with a thumbs up" width="595" height="970" loading="lazy">
  <figcaption>A morning brief from Google's demo: it surfaces the one thing needing a decision, offers the follow-up, and waits. Frame from Google's launch post, 14 December 2026.</figcaption>
</figure>

## Background work lives in Activity

Hand the agent a job and you keep talking; the work happens behind the thread. An animated Gemini
icon at the top of the screen shows the state, and it changes into the icon of whatever it is using,
so a Gmail task shows the Gmail mark.

Tap that icon and Activity opens. Four things live there: live steps for each running task, a Stop
button, a resume for tasks that need your input, and the review-and-approve list for actions it wants
to take. The concurrency ceiling is 15 tasks, shared with the compute-based limits that already apply
to Tasks in Gemini.

The permission prompts are where I would slow down. Before sending mail, changing a calendar event, or
acting on a website, the agent asks, and offers three answers: don't allow, allow once, always allow.
Google's help centre notes that "always allow" applies to your ordinary task threads as well as the
agent thread, and that you can revoke it later in settings. Start with "allow once" for the first
week. You will learn quickly which actions you are happy to leave unattended, and which ones deserve
a look every time.

<figure>
  <img src="{{ROOT}}assets/img/fig-gemini-agent-tasks.jpg" alt="Google's demo: three requests typed into the agent, 'Call the pharmacy for closing hours', 'Check emails for Saturday game RSVPs' and 'Order paper towels for Monday delivery', each with an app icon underneath, under a Working on it label" width="1000" height="912" loading="lazy">
  <figcaption>Three errands in one message, each routed to a different app. The icons under each line are the agent telling you where it is working.</figcaption>
</figure>

When the job needs a browser, a small preview appears above the conversation. You can watch it, take
over with "Take over task" and finish a step yourself, then hand control back. When it hits a sign-in
page, it asks whether to use Google Password Manager. That option is not offered everywhere, so if it
does not appear, sign in yourself and hand the task back; nothing breaks.

## Schedules are spoken, not configured

You can ask for a recurring job in plain language and the result lands in the same thread. "Every
Monday at 8, summarise unread emails from my daughter's school." The Scheduled page in the sidebar
keeps them in three groups: active, paused, completed. You can edit the time and the instruction, run
one immediately, or pause it. Completed schedules can only be deleted.

This is the feature that quietly replaces a stack of little automations. The limit is that it runs in
the agent thread, so it inherits the same permission behaviour. Anything that sends something outward
will still stop and ask.

## Gemini Live got the bigger upgrade

The same day brought a new Gemini Live, powered by Gemini 4 Live, on Android and iOS, free, in more
than 70 languages and dialects. It is available wherever Gemini Live already is, with the EEA, the UK,
Switzerland, and Nigeria excluded.

Three things changed. It works on several requests in parallel while you keep talking, so you can
rattle off a list and interrupt yourself without losing the thread. It acts on what you show it: point
the camera at a shelf and ask for an inventory in Sheets, share your screen and ask for the options in
a Doc. And it keeps working after you hang up, notifying you when the document, sheet, or draft is ready.

<figure>
  <img src="{{ROOT}}assets/img/fig-gemini-agent-live.jpg" alt="Google's demo of Gemini Live with the camera on a box of groceries: the on-screen instruction reads 'I'm sorting boxes for the local senior food shelter. Log these in a Google Sheet and start a Gmail draft to them.'" width="580" height="1080" loading="lazy">
  <figcaption>One spoken instruction, two outputs. In the demo, Live reads the box and starts both a Sheet and a Gmail draft.</figcaption>
</figure>

<figure>
  <img src="{{ROOT}}assets/img/fig-gemini-agent-draft.jpg" alt="The result in Google's demo: a Google Sheets file chip labelled Food Donation Inventory with an Open button, a note that the email draft is ready, and a Gmail draft card with a recipient, the subject 'Food donation, Drop-off confirmation' and a short body" width="800" height="920" loading="lazy">
  <figcaption>The same task after the call ended: a Sheet to open and a draft in Gmail, waiting for a human to press send.</figcaption>
</figure>

Google's wording on control here is worth reading closely. The post says the agent "is designed to"
ask before sending an email, editing a shared document, or updating a calendar invite. Designed to is
not a guarantee, and the footnote asks you to supervise and interrupt. Treat significant actions as
yours to approve, every time.

## What your country actually gets

This is the table to check before you plan a workflow around the agent. The four launch countries get
the thread; the extras are narrower, and they are the ones people assume they have.

<table>
<thead><tr><th>Capability</th><th>Where</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>Agent tab, morning brief, background tasks</td><td>US, Canada, Australia, South Korea</td><td>18+, personal account, free</td></tr>
<tr><td>Gmail, Calendar, Drive work; web research; Docs and Sheets</td><td>The four launch countries</td><td>Workspace connection required</td></tr>
<tr><td>Checkout with Google Pay</td><td>US only</td><td>Universal Commerce Protocol checkout coming</td></tr>
<tr><td>Calling businesses for quotes and stock</td><td>US, Canada, Australia, New Zealand</td><td>Summarised back into the chat</td></tr>
<tr><td>Text with Gemini (assign tasks by SMS)</td><td>US only</td><td>Proactive updates can go there instead of the thread</td></tr>
<tr><td>Google Messages connection</td><td>US, Android, beta</td><td>Google AI subscribers first</td></tr>
<tr><td>Upgraded Gemini Live</td><td>Global where Live exists</td><td>Excludes EEA, UK, Switzerland, Nigeria</td></tr>
</tbody>
</table>

Google says the agent expands to more countries early next year. Rollout inside the four is
gradual, and the help centre warns outright that it may not be available to you yet, so a missing tab
on launch day is normal rather than a broken account.

## Four prompts worth keeping

The pattern that works is the same one that works with any agent: say what the output is, say what to
leave out, and say what needs approval before it happens.

### 1. Reshape the morning brief

```text
In tomorrow's morning brief, include only emails with a deadline this week. Drop newsletters and
promotions. If an afternoon class clashes with anything, put that at the top.
```

### 2. Move a deadline from mail to calendar

```text
Find the conference registration email in my Gmail and pull out the deadline and the venue. Create a
calendar event called Registration deadline, one day before, at 9am. Ask me before you create it.
```

### 3. Research that ends in a document

```text
Compare three laptop options for January on price, weight, and battery life. Put it in a Google Doc
with a source link on every row. Tell me when it is finished, and do not buy anything.
```

### 4. Hands-free while you tidy up

```text
Stay on after I hang up. I am going to show you a shelf of storage bins; log what is in each one into
a Google Sheet, then stop. Do not send or share anything.
```

The last line of each prompt does most of the work. "Do not buy anything" and "do not send or share
anything" turn an open-ended agent into a bounded one, and you spend less time in the approval dialog.

## Limits, history, and the one thing that does not get deleted

Usage runs on the same compute-based limits as Tasks in Gemini, with up to 15 tasks running at once.
Paid Google AI plans get higher limits and more frequent proactive updates. Google has not published a
number for free accounts, so treat "free" as "not unlimited".

Two privacy details are worth knowing before you put your work email in it. Agent threads cannot be
shared as a public link, by design, because they are a running record of your personal day. And when
you delete the agent chat history, you delete the messages, the proactive updates, the schedules
created in that thread, and the background subtasks. Files the agent created in Drive, Docs, or Sheets
are not deleted with it. If it built a spreadsheet for you, that spreadsheet is yours to clean up.

Turning off proactive help stops the briefs but leaves your history, your memory, and your schedules
alone. The switch sits in Settings, under Task settings.

## Ten minutes to decide whether this is for you

Finish the setup, including the Workspace connection, or the brief will never arrive. Then say one
sentence about what you do not want to be told, which is faster than hunting for a preference.

Then hand it one real job and open Activity while it runs. Watching where it works alone and where it
stops to ask tells you more about the tool than any feature list, and it tells you where your own line
should sit.

## Sources

- Google, "Meet the new Gemini agent, built to stay steps ahead", 14 December 2026, Josh Woodward. [blog.google](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/)
- Google Korea, same announcement in Korean, 14 December 2026. [blog.google](https://blog.google/intl/ko-kr/company-news/technology/new-gemini-agent-kr/)
- Google, "The biggest upgrade to Gemini Live yet", 14 December 2026, Pulkit Kapur. [blog.google](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-live-agent/)
- Gemini Apps Help, "Use & manage your agent in Gemini Apps". [support.google.com](https://support.google.com/gemini/answer/19051148)
- Gemini Apps Help, "Gemini Apps Privacy Hub", updated 14 December 2026. [support.google.com](https://support.google.com/gemini/answer/13594961)
- Gemini release notes, 14 December 2026, country and language availability. [gemini.google](https://gemini.google/release-notes/)
