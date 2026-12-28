---
title: "How to analyze audio and video in ChatGPT with GPT-6.3 Astra"
slug: chatgpt-audio-video-understanding
deck: "GPT-6.3 Astra, released on 11 December, can listen to a recording and watch a video inside ChatGPT and Codex. Here is what it can do, where it stops, and how to ask with timestamps."
category: ai-workflows
date: 2026-12-28
image: assets/img/og-astra.jpg
hero: assets/img/fig-astra-og.jpg
cover: assets/img/cover-astra.jpg
image_alt: "A dark blue sky with an arc of blue and white stars, the words GPT-6.3 above and Astra below"
cover_alt: "A dark blue sky with an arc of blue and white stars, the words GPT-6.3 above and Astra below"
tags: AI workflows, ChatGPT, GPT-6.3 Astra, OpenAI, audio, video
---

On 11 December 2026 OpenAI released GPT-6.3 Astra, and with it two new abilities in ChatGPT
and Codex: it can listen to a recording you upload and watch a video you upload. Until now
the models leaned on tools, turning speech into a transcript or pulling still frames out of a
clip. Astra reads sound and motion directly as tokens, so a question can point at a moment.

That changes how you ask. Instead of "what happens in this video", you ask "what sounds are
audible between 00:20 and 00:35" or "what changes on screen between 00:10 and 00:20". That is
the order the Help Center sets out.

<figure>
  <img src="{{ROOT}}assets/img/fig-astra-og.jpg" alt="A dark blue sky with an arc of blue and white stars, the words GPT-6.3 above and Astra below" width="1600" height="900" loading="eager">
</figure>

## What you need to use it

Audio Understanding and Video Understanding both work on Plus, Pro, Business and Enterprise
plans. The Help Center names the places as ChatGPT Work and Codex. Access can differ between
the two even on one account, and in a managed workspace an administrator's settings may block
it. The Free plan cannot upload audio at all.

Since 14 December the separate Chat and Work tabs have been merged, so you pick GPT-6.3 Astra
from the model control in the message box. On Plus the Astra choices are Light and Medium. In
the desktop app, if a power slider appears first, open Advanced to choose the model. ChatGPT
and Codex share one usage allowance, so check Settings > Usage for what is left.

<table>
<thead><tr><th>Item</th><th>Where it stands</th></tr></thead>
<tbody>
<tr><td>Plans</td><td>Plus, Pro, Business and Enterprise. The Free plan cannot upload audio</td></tr>
<tr><td>Where</td><td>ChatGPT Work and Codex. Access can differ between the two on one account</td></tr>
<tr><td>Model</td><td>GPT-6.3 Astra, picked from the model control</td></tr>
<tr><td>Video</td><td>MP4 or WebM, up to 512 MB</td></tr>
<tr><td>Audio</td><td>WAV, MP3, M4A and more, up to 512 MB</td></tr>
<tr><td>Limits</td><td>Video Understanding is off in Temporary Chat and Lockdown Mode</td></tr>
</tbody>
</table>

<figure>
  <img src="{{ROOT}}assets/img/fig-astra-audio-help.jpg" alt="OpenAI Help Center article Analyze uploaded audio with Audio Understanding, showing the Overview, Availability and the four steps of Analyze a recording" width="1600" height="1135" loading="lazy">
</figure>

## Asking about a recording

The Help Center gives four steps. Start a new conversation in Work or Codex and select GPT-6.3
Astra. Attach a supported audio file you have permission to share. Ask what you want to know,
and if you know where it happens, add a timestamp or a short time range. Last, check important
details against the original recording; if the answer misses something, ask about a shorter
section.

Its own examples show the shape of the question: where background noise makes the speaker
hard to hear, what is audible in a given interval, and when two people start talking over each
other.

```text
Where does background noise make the speaker hard to hear?
```

```text
What sounds are audible between 00:20 and 00:35?
```

The Help Center warns that answers can miss quiet sounds or overlapping speech, and that
estimates of timing and of who is speaking can be wrong. Listen to the original for anything
that matters.

Audio uploads take WAV, MP3, OGG, FLAC, M4A, AAC, PCM, audio-only WebM and audio-only MP4,
up to 512 MB. A WebM or MP4 that is identified as video is not accepted as audio, so export a
sound-only file first. The file needs a valid, decodable audio stream.

For a plain transcript there is a second route. Pick GPT-6 in Chat and choose Instant, and it
can transcribe a recording of up to 6 minutes. GPT-6.2 in Chat does not support audio
understanding or transcription from uploads. Longer recordings may be processed in smaller
sections when Data Analysis is available, but that is best effort and very long files can time
out.

## Asking about a video

Attach an MP4 or WebM file up to 512 MB and ask the same way. The Help Center's uses are
summarising a clip, finding when something happens, comparing what is seen and heard, and
reviewing a recorded interface or animation.

```text
Summarize what happens and include timestamps for the key moments.
```

```text
What is said from 00:30 to 00:45, and what is visible at the same time?
```

Video Understanding may inspect only parts of a recording. It can miss brief events, fast
motion or small text, and its timestamps, transcriptions and speaker labels can be inaccurate.
A video with no audio track is still analyzed visually, and whether you get audio at all
depends on the chosen model and the client handling the video.

Video Understanding is unavailable in Temporary Chat and while Lockdown Mode applies, and it
cannot analyze Enterprise Key Management (EKM) encrypted source files.

<figure>
  <img src="{{ROOT}}assets/img/fig-astra-video-help.jpg" alt="OpenAI Help Center article Analyze uploaded videos with Video Understanding, showing the Overview and Availability sections, including that it is unavailable in Temporary Chat and Lockdown Mode" width="1600" height="975" loading="lazy">
</figure>

## How to attach a file

On the web, press the plus icon in the message box and choose Add photos &amp; files. Then say
what you want done: a summary, a comparison, a transcript. The request goes in the same message
as the attachment.

<figure>
  <img src="{{ROOT}}assets/img/fig-astra-upload.jpg" alt="The ChatGPT plus menu with Add photos &amp; files highlighted at the top, followed by the Help Center's three steps for using files in a conversation" width="1600" height="1207" loading="lazy">
</figure>

## Four things to put in a prompt

The Help Center stresses two things: the time range and the check. Add the output you want and
what to compare against, and one question gets much more useful.

<table>
<thead><tr><th>Slot</th><th>How to fill it</th></tr></thead>
<tbody>
<tr><td>Moment</td><td>"From 00:20 to 00:35". Give the start and end in seconds</td></tr>
<tr><td>Sound</td><td>Where background noise drowns the speaker, when two people start talking over each other</td></tr>
<tr><td>Picture</td><td>What changes in between, on-screen text or alerts, places where speech and screen disagree</td></tr>
<tr><td>Check</td><td>Ask for timestamps with the summary, and for uncertain points to be marked</td></tr>
</tbody>
</table>

The OpenAI Academy opens its lesson with a hotel ad. The on-screen text says "first morning";
the voiceover says "every morning". Astra compares the ad with the approved offer and, using
the ad schedule, flags 347 spots carrying that voiceover for someone to pause. Another Academy
prompt attaches a training video together with its written instructions and asks where someone
could get stuck because a step was shown without explanation, or because the narration differs
from what is on screen.

## The tennis rally that shows it off

OpenAI's announcement page uses a tennis rally shot from a single camera behind the server in
an AI-generated video. Listening for each racket hit and watching the movement of the players
and the ball, Astra reconstructed the ball's path in three dimensions: a perspective view of
how high it cleared the net and an overhead view of where it bounced.

<figure>
  <img src="{{ROOT}}assets/img/fig-astra-widget.jpg" alt="OpenAI's tennis rally widget: the original video with a yellow ball trail on the left, and perspective and overhead 3D views of the court on the right" width="1600" height="967" loading="lazy">
</figure>

The widget labels the sound of a 28-second rally separately: racket hits, bounces, shoe
squeaks, player grunts, crowd reaction and commentary, each with its own moment on the audio
timeline.

The announcement's evaluation charts point the same way. On LVBench, which asks questions
about hour-long videos, accuracy went from 89.5% for GPT-6.2 Astra to 90.6% for GPT-6.3 Astra
with perception, while the estimated cost per answer fell from $5.11 to $0.26. OpenAI says
Astra can encode video frames together instead of one at a time, and can decide to revisit a
few seconds of an hour-long video at a higher frame rate or listen again to a short exchange.

OpenAI's launch video shows one more use. Codex takes takes of a cello and piano performance
filmed from three angles and cuts a music video that follows the melody, choosing each shot by
which instrument is playing it.

## What does not work, and how to fix it

<table>
<thead><tr><th>Thing</th><th>Right now</th></tr></thead>
<tbody>
<tr><td>Temporary</td><td>Video Understanding is off in Temporary Chat. Attachments follow your workspace settings</td></tr>
<tr><td>Lockdown</td><td>Video Understanding is off while Lockdown Mode applies</td></tr>
<tr><td>EKM</td><td>Cannot analyze Enterprise Key Management encrypted source files</td></tr>
<tr><td>Free</td><td>No audio uploads on the Free plan</td></tr>
</tbody>
</table>

The Help Center's troubleshooting is short. If a file will not attach, check the supported
formats and try exporting audio as WAV. If it attaches but analysis does not start, confirm
GPT-6.3 Astra is selected and that audio analysis is available on your account. If the
attachment expired, upload it again. If the answer misses something, ask about a narrower time
range.

## Four prompts to copy

Two built on the Help Center and Academy examples and two written in the same shape.

```text
Summarise this meeting recording into decisions, open questions and next steps, each with a
timestamp. Mark anything you are unsure about as uncertain.
```

```text
Watch this training video together with the written instructions below. Find any step shown
without explanation, and any place where the narration differs from what is on screen. Give
the time, what you see, what you hear and a line I could record. If everything matches, say so.
```

```text
In the attached screen recording, find every moment when the screen changes between 00:10 and
00:20. For each one, tell me the sound at that moment and any text on screen.
```

```text
From this interview recording, pull out the requirements the candidate mentions, the
experiences they describe and the main conclusions. Attach a timestamp to each requirement.
```

## Sources

- OpenAI, "Introducing GPT-6.3 Astra", 11 December 2026. [openai.com](https://openai.com/index/introducing-gpt-6-3-astra/)
- OpenAI Help Center, "Analyze uploaded audio with Audio Understanding" and "Analyze uploaded videos with Video Understanding", checked 28 December 2026. [help.openai.com](https://help.openai.com/en/articles/20001743-analyze-uploaded-audio-with-audio-understanding)
- OpenAI Help Center, "Uploading files, audio, and videos to ChatGPT", checked 28 December 2026. [help.openai.com](https://help.openai.com/en/articles/8555545-uploading-files-audio-and-videos-to-chatgpt)
- OpenAI, "GPT-6.3 Astra in ChatGPT", ChatGPT release notes, 11 December 2026. [help.openai.com](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)
- OpenAI Academy, "Audio and video understanding: Catch what transcripts miss". [academy.openai.com](https://academy.openai.com/public/courses/audio-and-video-understanding-catch-what-transcripts-miss-enterprise-release-drop-a8mob)
- OpenAI, "Audio and Video Understanding in GPT-6.3 Astra", 11 December 2026. [youtube.com](https://www.youtube.com/watch?v=DGDYHz6j2-8)
- OpenAI, "Chat and Work are now in one place", ChatGPT release notes, 14 December 2026. [help.openai.com](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)
