---
title: "How to generate sound in ChatGPT and Codex"
slug: chatgpt-sound-generation
deck: "OpenAI added text-to-sound generation to ChatGPT and Codex on 23 December. Describe a sound and when it should play, and it builds the track. Here is what it can make, what it cannot, and how to prompt it."
category: ai-workflows
date: 2026-12-25
image: assets/img/og-sound.jpg
hero: assets/img/fig-sound-poster.jpg
cover: assets/img/cover-sound.jpg
image_alt: "An audio waveform built from scenes in OpenAI's sound demo: pool balls, the Golden Gate Bridge, a lantern-lit street and underwater fish"
cover_alt: "An audio waveform made from scenes in OpenAI's sound demo, with the words Build with sound underneath"
tags: AI workflows, ChatGPT, Codex, OpenAI, sound generation
---

On 23 December 2026 OpenAI added sound generation to ChatGPT and Codex. Describe the sound you
want in text and it produces stereo sound effects, ambience, instrumental music or speech for a
project. OpenAI says it is meant for videos, animations, games and other creative work.

The feature runs on a new model trained specifically to turn text into audio. OpenAI says it
works across reasoning models, but singles out GPT-6.3 Astra, which can see and hear a scene,
line sounds up with visual cues and refine anything from one effect to a whole layered soundscape.

<figure>
  <img src="{{ROOT}}assets/img/fig-sound-poster.jpg" alt="An audio waveform built from scenes in OpenAI's sound demo: pool balls, the Golden Gate Bridge, a lantern-lit street and underwater fish, with the words Build with sound underneath" width="1600" height="800" loading="eager">
</figure>

## What you need to use it

Sound generation is on every paid ChatGPT plan, worldwide, on the web and in the desktop app.
The Help Center does not list the mobile apps. In ChatGPT, open Work and set reasoning higher than
Instant. It is on by default for eligible accounts, and usage limits apply. The Sound System Card
puts the starting plan at Go. It is not available through the API yet.

<table>
<thead><tr><th>Item</th><th>Where it stands</th></tr></thead>
<tbody>
<tr><td>Plans</td><td>Go and above. Every paid ChatGPT plan, worldwide</td></tr>
<tr><td>Where</td><td>Web and desktop apps. The Help Center does not list mobile</td></tr>
<tr><td>Setting</td><td>In ChatGPT, use Work with higher reasoning. Not Instant</td></tr>
<tr><td>Limits</td><td>Counts toward your plan's usage limits</td></tr>
<tr><td>API</td><td>Not available</td></tr>
</tbody>
</table>

Since 14 December, ChatGPT and Codex share one usage allowance, so check Settings > Usage to see
what is left.

<figure>
  <img src="{{ROOT}}assets/img/fig-sound-help.jpg" alt="OpenAI Help Center article Generating sound in ChatGPT and Codex, showing the Overview, Availability and Add sound to a project sections" width="1600" height="1047" loading="lazy">
</figure>

## What it can make

There are four kinds of sound: effects, ambience, instrumental music, and speech or narration.
You can layer them into one track. OpenAI's demo video opens with a card saying Codex generated
all of the sound effects you are about to hear, then runs through pool balls, a wok on a burner,
a lantern-lit street and the Golden Gate Bridge above the clouds, each with matching sound.

<figure>
  <img src="{{ROOT}}assets/img/fig-sound-demo.jpg" alt="Four scenes from OpenAI's sound demo: pool balls on a green table, vegetables in a steaming wok, a street with red lanterns at sunset, and the Golden Gate Bridge rising above clouds" width="1600" height="808" loading="lazy">
</figure>

You can add sound to an existing project, or start a new one with audio in mind from the start.

## Four things to put in a prompt

Every request answers two questions: what sound, and when. OpenAI's own examples break down into
four slots.

<table>
<thead><tr><th>Slot</th><th>How to fill it</th></tr></thead>
<tbody>
<tr><td>Sound</td><td>&quot;quiet rain&quot;, &quot;a creaking door&quot;. Name the source, its texture and how loud</td></tr>
<tr><td>Timing</td><td>&quot;when the sky lights up&quot;. Tie the sound to the picture or give a timestamp</td></tr>
<tr><td>Length</td><td>&quot;throughout&quot;, &quot;for two seconds&quot;. Say how long or how often</td></tr>
<tr><td>Layers</td><td>&quot;quiet underneath, loud in front&quot;. Say what sits on top of what</td></tr>
</tbody>
</table>

OpenAI's first example is a single sentence:

```text
Add quiet rain throughout the scene and a clap of thunder when the sky lights up.
```

To change a result, describe the change instead of starting again:

```text
Make the rain quieter and delay the thunder by two seconds.
```

That is the whole interface: name the sound, say when, say how loud. Add a length or a mood if
the scene needs one.

## Sync to video with Astra

Attach a clip or a screenshot and the model can look at what happens and place sound to match.
OpenAI's announcement says GPT-6.3 Astra can see and hear your scene, sync sounds to visual cues
and refine everything from individual effects to an entire layered soundscape. If you want
effects only, say so and leave music and speech out. This sync is OpenAI's description of the
feature; check the result by ear.

## When it plays silent, and how to fix a take

The Help Center's fix is short: ask ChatGPT or Codex for one specific sound, then play the latest
version with the volume on. In a managed workspace, an administrator may have turned access off,
so check with them. To adjust, describe what to change in a sentence, such as making a sound
quieter or moving it two seconds later.

## What it will not do

<table>
<thead><tr><th>Thing</th><th>Right now</th></tr></thead>
<tbody>
<tr><td>Lyrics</td><td>Instrumental music only. Standalone songs, lyrics and singing are not supported</td></tr>
<tr><td>Voices</td><td>Dialogue and narration use synthetic voices. Voice cloning is not supported</td></tr>
<tr><td>Audio in</td><td>No audio inputs: cannot edit an upload, remove noise or use a clip as a reference</td></tr>
<tr><td>Style</td><td>Cannot ask for a specific artist's style. Describe instruments, mood and timing instead</td></tr>
</tbody>
</table>

For speech, the model reads a script you supply; the Sound System Card says it cannot reliably
generate speech without one. There is no way to clone a voice or clean up a recording you
already have, and you cannot ask for music in the style of a particular artist.

## Safety and watermark

The Sound System Card, also published 23 December, says two classifiers screen requests on the
way in and the audio on the way out. In its published evaluation the combined block rate was
98.7% overall, lowest for self-harm at 96.3% and sexual content at 96.6%. Every clip carries an
imperceptible SynthID watermark from Google DeepMind. OpenAI cautions that it can be harder to
detect in very short clips or when audio is mixed with other sound, and offers a public
verification tool.

<figure>
  <img src="{{ROOT}}assets/img/fig-sound-system.jpg" alt="Table 1 from the Sound System Card: input and output screening results by policy, with overall 95.4% input blocked, 87.6% output blocked and 98.7% blocked at either stage" width="1600" height="1225" loading="lazy">
</figure>

## Four prompts to copy

Two from OpenAI's Help Center and two written in the same shape.

```text
Add quiet rain throughout the scene and a clap of thunder when the sky lights up.
```

```text
Watch my attached 20-second clip and add a sound effect for everything that visibly happens, in
time with the picture. Keep soft cafe ambience underneath. No music and no speech.
```

```text
Make a 10-second upbeat background track for a short social video: acoustic guitar, light claps,
bright mood. Instrumental only, no lyrics or singing.
```

```text
Read this script in a calm documentary voice: "Today we are walking a quiet beach in the early
morning." Put gentle waves underneath.
```

## Sources

- OpenAI, "Add sound to your projects in ChatGPT and Codex", ChatGPT release notes, 23 December 2026. [help.openai.com](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)
- OpenAI Help Center, "Generating sound in ChatGPT and Codex", checked 25 December 2026. [help.openai.com](https://help.openai.com/en/articles/20001764-generating-sound-in-chatgpt-and-codex)
- OpenAI Deployment Safety Hub, "Sound System Card", 23 December 2026. [deploymentsafety.openai.com](https://deploymentsafety.openai.com/sound)
- OpenAI Developer Community, "Sound generation in ChatGPT and Codex", 24 December 2026. [community.openai.com](https://community.openai.com/t/sound-generation-in-chatgpt-and-codex/1447015)
- OpenAI, "Chat and Work are now in one place", ChatGPT release notes, 14 December 2026. [help.openai.com](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)
