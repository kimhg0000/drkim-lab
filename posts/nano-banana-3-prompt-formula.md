---
title: "Nano Banana 3 Prompt Formula: Fill Six Slots and You're Done"
slug: nano-banana-3-prompt-formula
deck: "Six slots, no blank spaces for the model to fill in. The formula, seven paste-ready templates, and the one line that keeps an edit from wrecking the original."
category: ai-workflows
date: 2026-12-10
image: assets/img/og-nano-banana-3.png
hero: assets/img/fig-nano-prompt-result.jpg
cover: assets/img/cover-nano-banana-3.jpg
image_alt: "Title card: Nano Banana 3 prompt formula, six slots"
cover_alt: "Illustration: a studio workbench with a graphics tablet, colour swatches, a camera, brushes and printed photo proofs"
tags: Nano Banana 3, Gemini, AI images, prompt guide, image editing
---

Since Nano Banana 3 arrived, the time I spend on image prompts has dropped sharply, and not because
the model got smarter at guessing. It stopped needing to guess.

Google released the model on 8 December 2026. Feature lists are everywhere by now, so this is the
part I actually use: the order in which I fill a prompt, what I write when I edit an existing photo,
and the templates I keep pasting. Documentation claims are marked as such. Everything else is what I
have done, repeatedly.

The honest version: the feature list is not the hard part. The hard part is the first ten seconds,
when the box is empty and you have to decide what to type.

## Five things that are actually different

**1. You can point at one thing.** Tap an object, sketch over it, or name it in words ("the red
umbrella") and the edit applies there. The rest of the frame stays put. I used to regenerate four
images to change one object; that step is gone.

**2. It can split an image into layers.** Ask for layers and the background, the objects, and the
text come apart, with the areas hidden behind an object filled in plausibly. You can then change the
background layer to night without repainting the subject.

**3. Text and color are controllable.** Swap a poster headline and the layout holds. Name a font to
change the style, give a HEX code to pin a color, and translate text inside the image into another
language.

**4. Transparent backgrounds come out directly.** For logos and stickers you no longer cut the
background afterwards. Say "transparent background, do not draw a checkerboard" and you are done.

**5. Repeated edits hold together.** Keep editing in the same conversation and the composition
survives. A character's face or a product's shape stays consistent from step to step, and a result
you like can be upscaled to 8K.

## The six-slot formula

A good prompt is not a beautiful sentence. It is a sentence with no blanks left in it. Every blank is
a decision the model makes for you, and it makes a different one each time.

Google's published prompt tips list the components. I reordered them for the way I write and pulled
lighting out as its own slot, because lighting is the single field that changes the mood most.

| Slot | In the example below |
| --- | --- |
| Subject | A researcher in her forties |
| Action | Closes her laptop and looks out of the window |
| Place | A rainy university office |
| Composition | Papers on the desk, a tote bag on the chair, medium shot from the side, shallow depth of field |
| Style | Cinematic photoreal |
| Light | Overcast afternoon window light |

Fill them in order and join the result:

```text
A researcher in her forties closes her laptop and looks out the window of a rainy university office.
Papers stacked on the desk, a canvas tote bag on the chair, medium shot from the side, shallow depth of field.
Cinematic photoreal, overcast afternoon window light, 16:9.
```

<figure>
  <img src="{{ROOT}}assets/img/fig-nano-prompt-result.jpg" alt="The generated scene: a researcher in a dark turtleneck seen in profile, laptop closed, rainy window light, a tote bag on the chair behind her" width="1672" height="941" loading="lazy">
  <figcaption>That sentence, run once, no retries. Six slots decided before the model saw it, which is why the light, the frame and the bag are where I asked for them.</figcaption>
</figure>

There is nothing fancy in that sentence, and every slot is decided. Compare it with "draw a student
studying": five of the six slots are left to the model. If the same request gives you a different
background and different clothes three times in a row, the prompt is not too short. It is empty.

You can write in any language, but style words tend to be more stable in English. `photorealistic`
and `cinematic` are established tokens; a literal translation is not always.

## Editing: name what changes, and what must not

In an edit you write two things: what to change and what to keep. Write only the first and the model
will improve the rest of the picture while it is in there. The closing line is what protects the
original.

```text
In this photo, change only the bag to deep green.
Keep the face, the expression, the background, and the lighting exactly as they are.
```

<figure>
  <img src="{{ROOT}}assets/img/fig-nano-before-after.jpg" alt="Before and after of the same photo: the tote bag on the chair changes from natural canvas to deep green, everything else identical" width="1894" height="941" loading="lazy">
  <figcaption>Left: the original. Right: one edit, bag to #1F4E3D, everything else named and kept. The face, the chair, the papers and the window light are untouched.</figcaption>
</figure>

Color names are approximate by nature. "Deep green" comes out slightly different each run; a HEX
code such as `#1F4E3D` comes out as one color. If a brand color is fixed, paste the code.

Do not open a new conversation to make another small correction. Inside one conversation the model
remembers the composition and the light you already settled on. The exception is when results keep
drifting: long conversations blur earlier instructions, and starting fresh is faster than arguing.

## Seven templates I paste

Swap the brackets. Everything else stays.

**1. Four scenes for a slide deck**

```text
Four images of three students discussing in a circle in a classroom.
Each image changes only the camera angle and the background. Bright natural daylight, photoreal, 16:9.
```

Four variations side by side beats one perfect attempt, because choosing is faster than describing.

**2. A card-news cover with text on it**

```text
Make a landscape cover image. Big headline reads "Winter Writing Workshop", smaller line below reads "18 December, 7 pm".
Flat deep navy background, a notebook and a pen on the right, 4:3.
```

Put text in quotation marks and keep it short. Unquoted text gets mixed into the instructions and
lands in the wrong part of the image.

**3. A transparent logo or sticker**

```text
Turn [club name] into a transparent-background sticker. Keep the background fully transparent and do not draw a checkerboard.
Simple line-based mark, slight white outline.
```

**4. One person in a group photo**

```text
In this group photo, change only the jacket of the person on the far right to charcoal gray.
Keep the faces, the expressions, the other people, the background, and the lighting as they are.
```

The more valuable the original, the longer the list of things to keep.

**5. A product shot that looks studio-lit**

```text
Place [product] on a light gray background lit softly from the upper left.
Faint shadow on the surface, product color stays #1F4E3D, 1:1.
```

**6. A blog thumbnail with room for a headline**

```text
Make a blog thumbnail. Leave the left side empty and put [object] on the right.
Calm beige background, generous margins, 16:9.
```

**7. Save your own style and call it back**

Once a custom style is saved, call it by name with an @ reference. The reference images, colors, and
typefaces are stored with it.

```text
Using [@my style], make a square announcement post for [event]. Use only #2E5AAC and white, keep the photos untouched.
```

## Style words and aspect ratios

Style adjectives are weaker than established terms. If you want the left-hand feeling, use the
right-hand words.

| What you want | What to put in the prompt |
| --- | --- |
| Looks like a real photo | `photorealistic`, `35mm photo` |
| Looks like a film still | `cinematic still`, `anamorphic` |
| Film texture | `film grain`, `Portra 400` |
| Flat drawing | `flat illustration`, `bold outline` |
| Watercolor | `watercolor`, `soft wash` |
| 3D character | `3D render`, `clay material` |

Aspect ratio belongs at the end of the sentence, written once. If it is repeated, or buried in the
middle, it gets ignored.

| Where it goes | Ratio | Note |
| --- | --- | --- |
| Instagram feed | 4:5 | The tallest ratio the feed shows in full |
| Square post | 1:1 | Profile pictures, stickers, logos |
| Stories and reels | 9:16 | Full screen, vertical |
| Blog thumbnail | 16:9 | Wide, horizontal |
| Poster and flyer | 3:4 | Print at 8K, after the result is chosen |

Resolution can be raised afterwards, so there is no reason to start at 8K. Pick the image you want,
then upscale: it saves both waiting time and quota.

## Five mistakes worth avoiding

**Changing several things at once.** Move the color and the position together and something
unrelated moves too. One change per turn is faster overall, even though it feels slower.

**Forgetting what must stay.** This is the most common edit mistake, and the fix is one sentence.

**Putting on-image text in unquoted words.** The instruction and the text merge, and letters appear
where you did not ask for them.

**Describing color only in words.** "Light blue" is a different color in every head.

**Opening a new conversation the moment a result disappoints.** Stay where you are and ask for one
small move: "closer", "make the sky more orange". You reach the picture faster.

## Five lines to check before you send

> Every one of the six slots is filled.
> The change and the things to keep are both written.
> Any text that belongs in the image is in quotation marks.
> The aspect ratio is stated once, at the end.
> You are changing one thing at a time.

## What to know

Images made with Nano Banana 3 carry an invisible SynthID watermark and C2PA provenance data, so the
file states that it is AI-generated. In some countries a visible watermark is added automatically as
well. Provenance can be checked in the Gemini app or in Google Search.

Availability is broad. General users reach it in the Gemini app, Google Search, and Gemini Notebook.
Google AI Pro and Ultra subscribers also get it in Google Pics, Docs, Slides, and Drive. Creators use it
through Flow, Figma Weave, Adobe, Comfy, and Unreal Engine; developers attach it through the Gemini
API and AI Studio.

One prompt returns up to four images, and up to ten on Google AI Pro and Ultra. Free accounts can
use it at 18 or over, with a lower limit, so leave margin for anything that matters.

The formula does not make you a better writer. It makes you a person who leaves no blanks, and that
turns out to be the whole trick: fill six slots, and when you edit, name what to change and what to
keep.

## Sources

- Google, "Nano Banana 3 brings precise creative control to your images", 8 December 2026. [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/)
- Google, "Prompting tips for Nano Banana Pro". [blog.google](https://blog.google/products-and-platforms/products/gemini/prompting-tips-nano-banana-pro/)
