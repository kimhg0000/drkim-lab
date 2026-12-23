---
title: "How to use Claude 3D Builds to design, test and print an object"
slug: claude-3d-builds-guide
deck: "Claude 3D Builds opened in beta on 21 December for Pro, Max and Ultra. Describe what you want, test it in a physics simulation, then export STL, 3MF or STEP."
category: ai-workflows
date: 2026-12-23
image: assets/img/og-3d-builds.jpg
hero: assets/img/fig-3d-builds-led.jpg
cover: assets/img/cover-3d-builds.jpg
image_alt: "Three views of a wall-mounted LED display case in Claude 3D Builds: the finished sign, the design exploded into its pieces, and a stress test of the middle section"
cover_alt: "A winged unicorn toy in the Claude 3D Builds editor, with the Editor, Try it and Build it tabs across the top"
tags: AI workflows, Claude, Claude 3D Builds, 3D printing, Anthropic
---

On 21 December 2026 Anthropic launched Claude 3D Builds in beta, a new kind of artifact for
designing physical objects. Describe what you want to make, or share a photo, sketch or CAD
file, and Claude builds a 3D model you can refine, test and export for a 3D printer. Anthropic
says you do not need any experience with computer-aided design to start.

The feature draws on better visual reasoning and spatial awareness in Opus 5.6 and Sonnet 5.6,
the two models released the same day. Anthropic's own examples are a wall-mounted case for an
LED display, designed with Opus 5.6, and a winged unicorn toy with working gears, designed
with Fable 5.2.

<figure>
  <img src="{{ROOT}}assets/img/fig-3d-builds-led.jpg" alt="Three views of a wall-mounted LED display case in Claude 3D Builds: the finished sign showing the time, weather and next train, the design pulled apart into its parts, and a stress test of the middle section" width="1600" height="1377" loading="eager">
</figure>

## What you need before you start

In beta, 3D Builds is on Pro, Max and Ultra plans only. It runs on the web, the desktop app,
iOS and Android. Anthropic says it works best on the web or in Claude Desktop, and on an
iPhone, iPad or Safari you need iOS or Safari 26.2 or later.

Claude needs cloud code execution and file creation switched on to make a design. In the Help
Center's words, turn on Create and edit files in Settings > Capabilities. The buttons and menus
are in English, but you can chat with Claude in another language.

A design counts toward your plan's usage limits and uses more than a typical chat. For the
holidays Anthropic is giving eligible Pro, Max, Ultra, Team and seat-based Enterprise plans up
to twice the usage from 21 December (11 am PT) to 3 January (4 pm PT). Accounts created before
21 December, 10 am PT, get it automatically; Free plans do not. Plans that started before that
cut-off also get one limit reset to use by 24 December, 11:59 pm PT.

<figure>
  <img src="{{ROOT}}assets/img/fig-3d-builds-editor.jpg" alt="The Claude 3D Builds editor showing a winged unicorn toy with a red mane and green gears, with Editor, Try it and Build it tabs, the Reset menu and Parts at the top right" width="1600" height="906" loading="lazy">
</figure>

## Two ways to start

In any chat, ask Claude to use 3D Builds and describe the object. Or hover over Your library
or Artifacts in the sidebar, click + and choose 3D Builds; it may sit under More. Claude opens
the new artifact in the conversation and starts designing.

Tell Claude what the object is for, any sizes it has to fit, and how you plan to make it. You
can attach a photo or sketch, and Claude may ask a few questions, such as which printer or
tools you have. A first design usually takes several minutes, and complex designs take longer.

## Editing tools

Ask for changes in the chat, or use the tools inside the artifact:

<table>
<thead><tr><th>To do this</th><th>Use this</th></tr></thead>
<tbody>
<tr><td>Show what to change</td><td>Click "Change", click or circle the spot, then describe the change</td></tr>
<tr><td>Set an exact size</td><td>Open Parts, pick a part and type a new value</td></tr>
<tr><td>Draw a shape</td><td>Click "Edit by hand"</td></tr>
<tr><td>Check a distance</td><td>Click "Measure"</td></tr>
<tr><td>See inside</td><td>Click "Section" or "Explode"</td></tr>
<tr><td>Go back a version</td><td>Click the version number at the top (for example v3), choose a version and click "Restore this version"</td></tr>
</tbody>
</table>

## Try it and stress tests are estimates

Try it is a view where you interact with the design in a scene with simulated physics, and new
designs include it. In Anthropic's launch video a hand pushes the unicorn along and the gears
turn its legs and flap its wings, while the bottom of the screen shows the speed and how many
turns the wheels have made.

A stress test estimates whether a part might bend or break under a load; ask for one in the
chat. The Help Center is blunt that these are estimates and a design that passes can still
fail. Stress tests check one part at a time, do not account for joints, tipping or sudden
impacts, and may not fully account for a print's infill. Anything that holds weight or affects
safety should be checked in real life and reviewed by a qualified person.

<figure>
  <img src="{{ROOT}}assets/img/fig-3d-builds-tryit.jpg" alt="The Try it view in Claude 3D Builds: the winged unicorn standing on a play mat beside coloured blocks and a green ball, with Speed 0.0 m/s, Wheel turns 4.3 and buttons for Push it along, Watch the gears and Restart" width="1600" height="902" loading="lazy">
</figure>

## Build it: parts, steps and the print file

The Build it view lays out the parts you need, how to make each one and how they fit together.
In the launch video the unicorn is 38 parts printed and put together in 11 steps. If you are
not 3D printing, the Help Center says Claude can also help you build with other materials,
including printable templates.

To 3D print a design, open Build it and, if you do not see the print bed, click Parts and then
View bed. Choose your printer, click Download 3MF, open the file in your printer's slicer and
check the settings, turning on supports if the design needs them. If you edit the design by
hand, the steps in Build it can go out of date; click Update to have Claude refresh them.

<figure>
  <img src="{{ROOT}}assets/img/fig-3d-builds-buildit.jpg" alt="The Build it view in Claude 3D Builds: parts laid out on the print bed, a Tools panel listing Print 38 parts and Put it together in 11 steps, and the step list with Add the front gear for a trot highlighted" width="1600" height="902" loading="lazy">
</figure>

## Export and import

Click Share and then Export to choose a format.

<table>
<thead><tr><th>Format</th><th>Use it for</th></tr></thead>
<tbody>
<tr><td>STL</td><td>Most 3D programs. Shape only</td></tr>
<tr><td>3MF</td><td>3D printing with colours and print settings</td></tr>
<tr><td>STEP</td><td>Opening the design in other CAD software. Shapes only, no feature history</td></tr>
</tbody>
</table>

STEP files include a design's shapes but not its feature history, and meshes such as scans and
sculpted figures cannot be exported as STEP.

To work on an existing design, drag a STEP, STL, 3MF or OBJ file onto an open design. You can
also attach one of those files, or a DXF or SVG file, in a chat and ask Claude to open it in a
3D Builds artifact. STEP files can be up to 400 MB, though large files are slow, and 3D Builds
cannot open other CAD formats, so export a STEP from your CAD program first.

<figure>
  <img src="{{ROOT}}assets/img/fig-3d-builds-printed.jpg" alt="The printed winged unicorn toy on a wooden table, with a white body, red mane and tail, cream wings and green gears inside the frame" width="1600" height="1290" loading="lazy">
</figure>

## Sharing, price and what it will not do

Designs are shared like any artifact. Someone with view-only access or a public link cannot
export the design directly, but if they also have 3D Builds they may be able to duplicate it
and export their own copy.

The plans that include 3D Builds are Pro at $20 a month ($17 a month billed yearly), Max at
$100 a month and Ultra at $200 a month. Free does not include 3D Builds; Sonnet 5.6 became the
default model on Free the same day.

<table>
<thead><tr><th>Item</th><th>Today</th></tr></thead>
<tbody>
<tr><td>Weapons</td><td>Claude is designed to decline weapons or weapon parts, including replicas, props and scale models</td></tr>
<tr><td>Characters</td><td>Copyrighted characters are declined and an original idea may be suggested instead</td></tr>
<tr><td>Deleted parts</td><td>A STEP export can keep a little data from a part you deleted; share STL or 3MF if that part is confidential</td></tr>
<tr><td>Large designs</td><td>Can be slow or fail to open, especially on phones</td></tr>
<tr><td>Language</td><td>Buttons and menus are in English; you can chat in other languages</td></tr>
</tbody>
</table>

## Four prompts to copy

Two from Anthropic's Help Center and launch article, and two written in the same shape.

```text
Use 3D Builds to design a headphone hook that clips onto a 25 mm desk. I'll print it in PLA.
```

```text
Use 3D Builds to design a low bookshelf that fits under my window, 48 inches wide and 28
inches tall. I have a saw and a drill. Include a shopping list and assembly steps.
```

```text
Use 3D Builds to make a winged unicorn that walks and flaps its wings when I push it. Show off
the gears, skip the motors, and make sure I can print it on a home 3D printer.
```

```text
Use 3D Builds to design a monitor stand 60 cm wide and 8 cm tall, with room for a keyboard
underneath. I'll print it in PLA. Run a stress test at 5 kg.
```

## Sources

- Anthropic Changelog, "Introducing Claude 3D Builds, now in beta", 21 December 2026. [claude.com](https://claude.com/changelog/design-3d-parts-in-claude)
- Claude Help Center, "Get started with Claude 3D Builds", checked 23 December 2026. [support.claude.com](https://support.claude.com/en/articles/19151300-get-started-with-claude-3d-builds)
- Anthropic, "Turn ideas into physical objects with Claude 3D Builds", 21 December 2026. [claude.com](https://claude.com/resources/articles/claude-3d-builds)
- Claude Help Center, "Holiday 2026 usage promotion", checked 23 December 2026. [support.claude.com](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion)
- Anthropic, "Claude Opus 5.6 and Claude Sonnet 5.6", 21 December 2026. [anthropic.com](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)
- Claude, pricing page, checked 23 December 2026. [claude.com](https://claude.com/pricing)
