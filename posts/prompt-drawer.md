---
title: "Thirty-four prompts on one page: the drawer where I keep the ones I actually use"
slug: prompt-drawer
deck: "The prompts I reuse were scattered across chat logs, notes and half-finished documents. So I put them on one public page: 34 of them in six themes, a copy button on every card, in English and in Korean."
category: ai-workflows
date: 2026-12-16
image: assets/img/og-prompt-drawer.jpg
hero: assets/img/fig-prompt-drawer-hero.jpg
cover: assets/img/cover-prompt-drawer.jpg
image_alt: "The Prompt Drawer page: the headline Paste it. Meet yourself., a sticker reading 34 prompts in 6 themes, and a sample card for the AI receipt with a Copy this prompt button"
cover_alt: "The cover shows the real Prompt Drawer page: the six theme filters above a row of prompt cards, with the first card reading Copied"
tags: prompt library, AI prompts, ChatGPT prompts, AI workflows, prompt writing
---

Every few weeks I rewrite the same prompt from memory. The good version is in a chat from March.
A better version is in a document I never finished. An old note has a fragment of it, with the
wording I liked. Then I spend ten minutes reconstructing something I already wrote.

So this month I built the obvious thing. One page that holds the prompts I actually reuse, with a
button that copies the whole prompt, and nothing else to click. It is called The Prompt Drawer and
it is live: [deskinkorea.com/prompts](https://deskinkorea.com/prompts) in English and
[deskinkorea.com/ko/prompts](https://deskinkorea.com/ko/prompts) in Korean. Thirty-four prompts,
six themes, no account, no download.

<figure>
  <img src="{{ROOT}}assets/img/fig-prompt-drawer-hero.jpg" alt="The top of the Prompt Drawer page: the headline Paste it. Meet yourself., a button that copies a random prompt, a badge reading 34 prompts in 6 themes, and a sample card for the AI receipt" width="1440" height="706" loading="lazy">
  <figcaption>The page as it opens: one headline, two buttons, and a sample card so you can see what a prompt looks like before you scroll. Screenshot of deskinkorea.com/prompts, 16 December 2026.</figcaption>
</figure>

## Why a page, and not a notes app

I tried the notes app first. The problem was not storage, it was finding. A note is a document I
have to remember the name of, and the prompts I reuse are not memorable documents; they are answers
to situations. "Something to make my year look like a receipt." "Something that tells me what I keep
avoiding." "Something to paste at 11pm when I cannot decide whether to quit."

Chat history is worse. It is chronological, so it is organised by when I needed something, not by
whether it worked. The prompts that survived are the ones I typed again, month after month, which is
exactly the thing a library is for.

So I set one test for the page: open it on a phone, find something in ten seconds, paste it into
whichever assistant I am using. Everything below is the result of that test, not of a design brief.

## What is on it

Six themes, chosen by the moment you reach for them rather than by the model or the task type:

- **Year in review** (6): a letter, a receipt, recap cards, an awards ceremony, five keywords.
- **A manual for me** (6): the patterns you repeat without noticing, a product manual written about you.
- **Roast mode** (5): no compliments. A report card, an excuse collection, an honest list of unfinished things.
- **Draw it** (5): for assistants that can make images. Your desk, your life as one picture, a game character card.
- **What if** (7): your life as a film, an encyclopedia entry, a restaurant menu, a Joseon-era job.
- **Next year** (5): a letter from five years ahead, questions to answer in a year, a list of things to stop doing.

Every card carries four things: a title, one line about what comes back, small badges that tell you
what the prompt needs (chat history, image generation), and the copy button. If you want to read
before you copy, "Read the prompt" opens the text in place.

<figure>
  <img src="{{ROOT}}assets/img/fig-prompt-drawer-library.jpg" alt="The prompt library on the English page: filter chips for All, Year in review, A manual for me, Roast mode, Draw it, What if and Next year, the heading Year in review, and six cards; the first card's button reads Copied and a toast says the prompt was copied" width="1440" height="945" loading="lazy">
  <figcaption>The chips filter the list by theme. The first card has just been copied: the button changes to Copied and a short message at the bottom of the screen tells you to paste it into your assistant.</figcaption>
</figure>

The chips carry the count, so you can see the shape of the library without scrolling: 34 in total,
six in the year-end group, five in the ones that need a drawing model.

## Three steps, and one of them is the whole point

<figure>
  <img src="{{ROOT}}assets/img/fig-prompt-drawer-steps.jpg" alt="The How it works section: three numbered cards reading Copy one you like, Paste it into your AI, and Save it and share it" width="1440" height="474" loading="lazy">
  <figcaption>The page's own three steps. The middle one is the reason the other two exist.</figcaption>
</figure>

Copy, paste, save. ChatGPT, Claude and Gemini all work, and so does anything else that accepts text.
The one rule worth repeating is the last one: before you post a result, read it once for your own
name, your workplace, a contact detail, something you would not put on a slide.

## The ones I keep coming back to

**The AI receipt.** It asks the assistant to itemise everything you have used it for, price each
item at what a human would have charged, and draw the total as a thermal-paper receipt. The point is
not the number. It is the item names: the assistant has to decide what you actually asked for, and
reading that list is a strange and specific kind of year-end review. Two versions of the prompt are
in the library, one for assistants that can draw and one that falls back to plain text.

**A manual for me.** The prompt asks for a product manual about you: overview, recommended operating
conditions, cautions, common faults and how to fix them, how to recharge, what the warranty does not
cover. I expected a joke. The cautions section was more accurate than I wanted it to be.

**One small habit.** This is the shortest useful one in the library, so here it is in full:

```text
Based on what you know about me, suggest one small habit worth adding to my week.
- It has to take five minutes a day or less.
- Explain why this habit and not another one, using my own patterns as evidence.
- Say when, where and after what I should do it.
- Name the most likely reason I will drop it, and what to do about it.
```

The fourth line is the one that makes it work. Without it you get a habit; with it you get a plan for
the week you stop.

## What the page needs from your assistant

Most of these prompts are only good if the assistant can see your history, so the first thing to check
is the memory or chat-reference setting. With it off, every answer comes back generic, and it is easy
to blame the prompt.

Use the assistant you have used longest. A model with a year of your conversations writes a better
year-end letter than a better model you installed yesterday. If you are starting fresh somewhere,
paste a short introduction of yourself alongside the prompt.

If the result is flat, ask a second time: "be more specific" and "show me the conversations this is
based on" are usually enough. And keep the outputs in proportion. These are prompts for reflection,
not assessment tools; nothing here diagnoses anything, and the page says so in its footer.

## What it does not do

No accounts and no storage. The page copies text to your clipboard; pasted prompts and their answers
live in whichever assistant you use. The only counting is the page counter described in the site's
privacy policy.

It also does not promise a good answer. A prompt is an instruction, not a guarantee, and the same
prompt gives a different result on a different week of your own history.

The Korean version is not a translation. Both were written separately, because "write me a year-end
letter about the year I just had" sounds like a task in Korean and like a greeting card in a
literal translation. If you write in both languages, the two pages are worth comparing.

## Where to find it

The library is at [deskinkorea.com/prompts](https://deskinkorea.com/prompts), and the Korean page at
[deskinkorea.com/ko/prompts](https://deskinkorea.com/ko/prompts). Both are linked from the top of this
site and neither needs anything installed.

If you want the longer prompts behind this page, two earlier notes go deeper: the six-slot formula in
[the Nano Banana 3 prompt guide]({{ROOT}}posts/nano-banana-3-prompt-formula/) and the five prompts
in [the Gemini Notebook walkthrough]({{ROOT}}posts/gemini-notebook-5-prompts/). The library is where
those methods end up once they survive a month of use, which is the only test I trust.
