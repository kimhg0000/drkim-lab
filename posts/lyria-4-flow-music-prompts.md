---
title: "How to prompt Lyria 4 in Google Flow Music"
slug: lyria-4-flow-music-prompts
deck: "Lyria 4 writes a plan for the song before it plays a note. Six details in the prompt, and four kinds of edit afterwards, do most of the work."
category: ai-workflows
date: 2026-12-18
image: assets/img/og-lyria4.jpg
hero: assets/img/fig-lyria4-song-plan.jpg
cover: assets/img/cover-lyria4.jpg
image_alt: "Google's own illustration of a Lyria 4 song plan: a dark card listing a 48 second track at 92 BPM, then timestamped Verse 1, Pre-Chorus and Chorus sections with production notes and lyrics"
cover_alt: "The Lyria 4 song plan card: the title, duration 48, bpm 92, the instrumentation line, and three timestamped sections with their lyrics"
tags: AI music, Lyria 4, Google Flow Music, prompt guide, AI workflows
---

Google put its newest music model, Lyria 4, into Flow Music on 15 December 2026 and called it the
Nano Banana of music generation. One line of text producing a song is not new. What changed is that
you can now fix four bars without throwing the rest of the track away.

I went through the launch post, the Korean version of it, the DeepMind model card and the official
Lyria prompt guide on 18 December 2026. The screenshots below are Google's own material. Where
something is my habit rather than documentation, I say so.

<figure>
  <img src="{{ROOT}}assets/img/fig-lyria4-song-plan.jpg" alt="A Lyria 4 song plan: the title Cool Right Down, duration 48, bpm 92, one line of instrumentation, then timestamped Verse 1, Pre-Chorus and Chorus sections, each with a production note in a quote line and four lines of lyrics" width="1600" height="900" loading="eager">
</figure>

## The plan comes before the music

Lyria 4 does not start generating from your sentence. It first writes a song plan: the sections from
intro to outro, the tempo, the instruments, the style, the lyrics, and a timestamp for each section.
Tracks run from 45 seconds to five minutes, with a default output of up to three minutes, rendered at
48 kHz stereo.

That plan is why editing works. When you ask for a change "between 0:32 and 0:48", the model is not
guessing where 0:32 is. It wrote that boundary itself.

## Six things to put in the prompt

The official prompt guide groups its advice into the same six buckets, and the words in them are the
ones the model recognises. Keep the music vocabulary in English even if you write the rest in your
own language.

**Genre first.** Lead with the genre, and use its keywords: `Lo-Fi Hip Hop`, `Neo-Soul`, `Synthpop`,
`Orchestral Score`, `Piano Ballad`, `Boom-Bap`, `Contemporary R&B`. Era and region work too, as in
`2000s mainstream R&B` or `Berlin minimal techno`.

**Instruments only where you care.** The model picks a plausible band for the genre on its own, so
name the instrument that matters and describe how it sounds. `warm analog synth pads under a dry
intimate guitar` gets you further than a list of five instruments.

**Tempo, key and mood as numbers and adjectives.** `92 BPM`, `in D minor`, plus one or two words from
the guide's list: `Dreamy`, `Nostalgic`, `Triumphant`, `Melancholic`, `Whimsical`.

**Structure as arrows or seconds.** `[Intro] -> [Verse 1] -> [Chorus] -> [Bridge] -> [Outro]` is
understood as written, and so is a timing instruction like `chorus kicks in at 22 seconds`.

**Vocals with a character.** Gender, range and timbre: `Male Baritone, deep and velvet-smooth` or
`Female Alto, rich and husky`. For no singing at all, say `instrumental, no vocals`.

**Lyrics, yours or its.** Under a `Lyrics:` header, tag each part with `[Verse]` and `[Chorus]` and
write the lines you want sung. Parentheses mark backing vocals and ad-libs. Ask it to write instead,
and describe the story and the emotion rather than supplying lines.

<figure>
  <img src="{{ROOT}}assets/img/fig-lyria4-stems.jpg" alt="A stem view from Google's demo: rows labelled Vocals, Drums, Bass and Instrumental, each with option chips such as Smooth Tenor, Relaxed Groove, House Pulse and Lo-Fi Neo-Soul" width="1600" height="900" loading="lazy">
</figure>

## Three prompts to copy

A bed for a talking-head video. The last line is what stops the music from fighting the voice.

```text
A warm Lo-Fi Hip Hop instrumental for a vlog, 82 BPM, in F major, dusty piano and vinyl crackle,
soft brushed drums, no vocals. Keep it calm and loopable, and never let the chorus fully open up.
```

A hook for a 30-second vertical video, where the chorus has to arrive before the thumb moves.

```text
An upbeat synthpop track for a 30-second short, 118 BPM, bright female vocal, shimmering synths.
Put the hook at 3 seconds and bring in the chorus at 8 seconds. Structure [Intro] -> [Chorus] -> [Outro].
```

A ballad with your own lyrics. The sentence about keeping them intact is worth adding every time.

```text
A piano ballad in D major, 72 BPM, warm male baritone, close-mic vocal. Strings enter in the second
verse and stay through the last chorus. Keep the lyrics exactly as written below.
Lyrics:
[Verse 1]
The kitchen light is on at half past three
[Chorus]
And I am still here, still here
```

## Editing is where the time goes

Four edit types cover most of the work. Each one names what should change and what must not.

A window of the track:

```text
Between 0:32 and 0:48, replace the synth lead with a gritty blues electric guitar solo, and keep
everything before 0:32 and after 0:48 unchanged.
```

One stem at a time. Doing two at once makes it impossible to tell which request landed.

```text
Swap the synth bass for a warm fingerpicked Motown electric bass. Keep the vocals and drums exactly
as they are.
```

The whole track in another genre, melody and words intact:

```text
Turn this into a UK garage remix at 132 BPM with shuffled drums, but keep the vocal melody and lyrics
identical.
```

Lyrics in another language. Translation supports English, Spanish, French, Italian, Portuguese and
Japanese, and keeps the singer's timbre and the melody.

```text
Translate the Chorus into Spanish with the same melody, tempo and vocal timbre.
```

<figure>
  <img src="{{ROOT}}assets/img/fig-lyria4-inpaint.jpg" alt="A waveform with two markers set at 01:04:02 and 01:12:36 and the span between them shaded, illustrating the section a Lyria 4 inpaint request would replace" width="1600" height="900" loading="lazy">
</figure>

## What the free plan actually gives you

Flow Music is free to sign in to with a Google account, no card, if you are 18 or older and in a
supported country. The free plan gets daily top-up credits, two generations at a time, downloads as
mp3, wav or m4a, and stem downloads. Paid plans add credits and more parallel generations, and
Google AI Plus, Pro and Ultra memberships carry the Starter, Plus and Member plans with them.

<table>
<thead><tr><th>Plan</th><th>What you get</th></tr></thead>
<tbody>
<tr><td>Free, $0</td><td>Daily top-up credits, all core features, 2 generations at a time, mp3, wav and m4a downloads, stem downloads</td></tr>
<tr><td>Starter, $8 a month</td><td>3,000 credits a month (about 600 songs), 8 at a time, $6 a month billed yearly</td></tr>
<tr><td>Plus, $24 a month</td><td>10,000 credits a month (about 2,000 songs), 12 at a time, $18 a month billed yearly</td></tr>
<tr><td>Member, $64 a month</td><td>30,000 credits a month (about 6,000 songs), 16 at a time, $48 a month billed yearly</td></tr>
</tbody>
</table>

<figure>
  <img src="{{ROOT}}assets/img/fig-lyria4-plans.jpg" alt="The Flow Music pricing page with four cards: Free at $0, Starter at $6, Plus at $18 and Member at $48 per month on yearly billing, each listing credits and features" width="1105" height="448" loading="lazy">
</figure>

There is also a Turntable menu: listen to two samples for ten seconds each, vote for the better one,
and you get extra credits. It is the cheapest way to keep generating while you decide whether the
paid plans are worth it.

## Where the model runs

Flow Music is the only place with the full editing set today, on the web and in the iOS and Android
apps, including music videos. The Gemini app has an early preview for AI Ultra subscribers, with
editing and wider access following over the coming months. Developers get it in AI Studio and the
Gemini API, where instrumental uploads work now and vocal uploads are still to come.

## Two things to check before the track goes into a video

Every generated or edited track carries a SynthID watermark, which can be checked in the Gemini app
or on Google's SynthID page. Google says it does not claim ownership of what you create, and that you
are responsible for the inputs and for how the output is used.

The limits Google lists are worth knowing before you promise a client a finished mix: very short
edits inside a dense mix, detailed mixing moves, complex time signatures and lyric pronunciation in
some languages are all still improving. Vocal uploads depend on your region, so if the recording
button is missing, that is the reason rather than your account.

## Sources

- Google, "Introducing Lyria 4 in Google Flow Music", 15 December 2026. [blog.google](https://blog.google/innovation-and-ai/models-and-research/google-labs/introducing-lyria-4/)
- Google Korea, the same announcement in Korean, 16 December 2026. [blog.google](https://blog.google/intl/ko-kr/company-news/lyria-4-kr/)
- Google DeepMind, "Lyria 4 model card", December 2026. [deepmind.google](https://deepmind.google/models/model-cards/lyria-4/)
- Google AI Studio, "Lyria prompt guide". [aistudio.google.com](https://aistudio.google.com/docs/lyria-prompt-guide)
- Google Flow Music, pricing page, checked 18 December 2026. [flowmusic.app](https://www.flowmusic.app/pricing)
- Google Flow Help, "Get started with Google Flow Music" and "Create & manage songs". [support.google.com](https://support.google.com/flow/answer/17083868)
