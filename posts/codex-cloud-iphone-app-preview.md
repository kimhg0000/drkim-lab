---
title: "How to prototype an iPhone app from your iPhone with Codex Cloud"
slug: codex-cloud-iphone-app-preview
deck: "Codex Cloud added live iPhone and iPad app previews on 28 December. Describe an app in a cloud task and try it beside the chat, with no Xcode setup. The preview is a browser prototype, not an installed app: building, signing and installing still takes a Mac with Xcode."
category: ai-workflows
date: 2026-12-30
image: assets/img/og-codex-preview.jpg
hero: assets/img/fig-codex-preview-chat.jpg
cover: assets/img/cover-codex-preview.jpg
image_alt: "OpenAI's Codex Cloud demo end card: the words Preview iOS apps in Codex Cloud beside a phone running a snowboarding game with a FLIP button, and a score of 500"
cover_alt: "OpenAI's Codex Cloud demo end card: the words Preview iOS apps in Codex Cloud beside a phone running a snowboarding game with a FLIP button, and a score of 500"
tags: AI workflows, Codex, Codex Cloud, OpenAI, iOS, iPhone app development
---

On 28 December 2026 OpenAI added live app previews to Codex Cloud, for iPhone and iPad apps.
You describe what you want in a cloud task, from a computer or from the phone itself, and a
running preview appears beside the chat. You can tap through it, ask for a change, and try
again. OpenAI's line is "no Xcode setup required."

The preview is a browser prototype, not an installed app. Opening the private link in the chat
does not install anything on your phone, and building, signing and installing the native app
still takes a Mac with Xcode. Here is what the preview covers, where it stops, and the steps
from an empty chat to a first working screen.

<figure>
  <img src="{{ROOT}}assets/img/fig-codex-preview-chat.jpg" alt="Codex Cloud demo: the chat says Add backflips to my iOS game, edited Tricks.swift +7 -1, and I added a button! Tap Flip in midair, beside a SwiftUI Preview of a snowboarding game with a FLIP button" width="1600" height="900" loading="eager">
</figure>

## What opened on 28 December

The OpenAI Developers account (@OpenAIDevs) announced it on 28 December: on desktop or mobile,
describe the iOS app you want to build in Codex Cloud, interact with a live preview right
alongside your chat, and iterate as you go. A post with the same wording went up on the OpenAI
Developer Community forum the same day.

Before this, checking on a Codex task from an iPhone meant connecting remotely to Codex on a Mac
running Xcode; 9to5Mac recaps the May launch of Codex in the ChatGPT iPhone app. With Codex
Cloud, OpenAI supplies the computer. Each task gets its own workspace and can keep running while
your computer is asleep. The preview opens in a browser.

## What you need first

The Help Center article "Using Codex Cloud" puts it plainly: with Codex Cloud access on ChatGPT
Plus, Pro or Business, you can try an iPhone or iPad app in your browser without setting up
Xcode. In a managed workspace an administrator also controls Codex Cloud access.

The plan article ("Using Codex with your ChatGPT plan") says Codex Cloud is available to eligible
Plus, all Pro tiers, Business, Enterprise, Healthcare and Education accounts, subject to rollout
and workspace settings, and is not included with Free or Go (Codex itself is). The preview
section, though, names only Plus, Pro and Business. Whether the preview appears on an
Enterprise or Education workspace is not stated in the documentation, so check your workspace.
Cloud access is off by default for Enterprise workspaces that have not enabled it.

Environments are created and published on the web or in the desktop app; on the phone you select
an environment that already exists. If the Default environment appears in the picker, you can
start without a repository at all. At launch, standard Codex Cloud environments carry no
separate VM charge, and model usage counts toward your normal Codex usage limits. OpenAI does
not say how much of that allowance a preview uses.

<table>
<thead><tr><th>Item</th><th>Where it stands</th></tr></thead>
<tbody>
<tr><td>Plans</td><td>Plus, Pro and Business with Codex Cloud access. Free and Go do not include Codex Cloud</td></tr>
<tr><td>Access</td><td>In a managed workspace an admin controls Codex Cloud. Off by default for Enterprise workspaces that have not enabled it</td></tr>
<tr><td>Environ.</td><td>Created and published on the web or in the desktop app. On a phone you pick an existing or default environment</td></tr>
<tr><td>Devices</td><td>iPhone and iPad previews in the browser. Android and Apple Watch are not supported</td></tr>
<tr><td>Install</td><td>Opening the link does not install the app. Building, signing and installing need a Mac with Xcode</td></tr>
<tr><td>Cost</td><td>No separate VM charge for standard cloud environments at launch. Model use counts toward your Codex usage limits</td></tr>
<tr><td>State</td><td>Saved VM state is recoverable for up to 7 days after the last turn or task resume</td></tr>
</tbody>
</table>

<figure>
  <img src="{{ROOT}}assets/img/fig-codex-preview-help.jpg" alt="OpenAI Help Center article Using Codex Cloud, section Preview an iPhone or iPad app: try an iPhone or iPad app in your browser without setting up Xcode; Android and Apple Watch previews are not supported; opening the link does not install the app" width="1600" height="678" loading="lazy">
</figure>

## From a chat to a first preview

Combining the Help Center and the ChatGPT Learn walkthrough, the path is five steps.

1. Choose Cloud. On the web or in the desktop app, start a chat and choose Work in > Cloud. On
the phone, open Codex in ChatGPT.

2. Choose an environment. Pick Default environment if it is offered. For a project with a
repository, create the environment on the web or in the desktop app first: Select environment >
Create environment, pick the repository, let Codex install dependencies and run its checks, then
Publish. On the phone, select that published environment.

3. Describe the app. Say what you want and ask Codex to show you a preview. The prompt in
OpenAI's demo was one line: "Add backflips to my iOS game."

4. Try the controls. Tap around in the preview, then tell Codex what to change, in the same
task. To open the preview on your phone, sign in with the account that owns the cloud
environment and open the private link from the chat.

5. Move to a Mac. To build, sign and install the native app you need a Mac with Xcode. Opening
the preview link installs nothing.

<figure>
  <img src="{{ROOT}}assets/img/fig-codex-preview-quickstart.jpg" alt="ChatGPT Learn, Get started with Codex Cloud: 1 Choose Cloud, 2 Choose an environment, 3 Send your first task" width="1600" height="1490" loading="lazy">
</figure>

## What the demo shows

OpenAI's demo is a snowboarding game called Powderline. On the iPhone, the composer shows the
cloud environment powderline-ios and the model GPT-6.3 Astra on Medium. The prompt is "Add
backflips to my iOS game."

<figure>
  <img src="{{ROOT}}assets/img/fig-codex-preview-phone.jpg" alt="The iPhone Codex composer in OpenAI's demo: cloud environment powderline-ios, the prompt Add backflips to my iOS game, and GPT-6.3 Astra Medium selected" width="1600" height="900" loading="lazy">
</figure>

Codex edits Tricks.swift (7 lines added, 1 removed) and replies: "I added a button! Tap Flip in
midair." Beside the chat is a SwiftUI Preview window holding a 408 x 864 phone frame, with
Phone, View and Reload controls underneath and the new FLIP button at the bottom right of the
game.

While Codex drives the preview, the bar below reads "Codex has control" with a Take over
button. Take over flips it to "You have control" and Return control. Steer the snowboarder up
the ramp and tap FLIP in the air for "BACKFLIP +500". 9to5Mac adds the obvious next move: if
the button is a stretch for your thumb, ask Codex to move it and try the jump again.

<figure>
  <img src="{{ROOT}}assets/img/fig-codex-preview-flip.jpg" alt="A frame from OpenAI's demo: the snowboarder mid backflip above a snow slope, with BACKFLIP +500 on screen" width="1600" height="900" loading="lazy">
</figure>

## Four things to put in a prompt

A one-line prompt can produce an app. To get the screen you pictured on the first pass, put
four things in it.

<table>
<thead><tr><th>Slot</th><th>How to fill it</th></tr></thead>
<tbody>
<tr><td>Screen</td><td>The kind of app, what the first screen shows, how many screens there are</td></tr>
<tr><td>Action</td><td>What happens when a control is tapped, and whether it saves anything or sends a notification</td></tr>
<tr><td>Limits</td><td>Things you will not use, such as a server or sign-in, plus conditions like dark mode</td></tr>
<tr><td>Check</td><td>"Show me a preview when it is done", and after a change, "show me the preview again"</td></tr>
</tbody>
</table>

The preview is best for small rounds of change. If a button is cut off or text overflows,
describe what you see: "The button at the bottom right is clipped. Move it up 20 points and
make it 44 points tall." Then add one line: "Show me the preview again."

## What it does not do yet

<table>
<thead><tr><th>Thing</th><th>Right now</th></tr></thead>
<tbody>
<tr><td>Devices</td><td>iPhone and iPad previews only. Android and Apple Watch are not supported, with no date given</td></tr>
<tr><td>Link</td><td>The preview is a private link. Sign in with the account that owns the cloud environment</td></tr>
<tr><td>New task</td><td>A new task gets a separate workspace and does not recover another task's uncommitted changes</td></tr>
<tr><td>State</td><td>VM state is recoverable for up to 7 days after the last turn or resume. Commit important work</td></tr>
<tr><td>SwiftUI</td><td>9to5Mac, citing OpenAI's support documentation, reports a subset of SwiftUI. The Help Center page does not mention SwiftUI</td></tr>
<tr><td>Admin</td><td>A managed workspace's admin controls cloud access. Enterprise is off by default</td></tr>
</tbody>
</table>

Two notes need care. One is SwiftUI: 9to5Mac, citing OpenAI's support documentation, reports
that the browser preview supports a subset of SwiftUI. The "Using Codex Cloud" Help Center page
we checked does not contain the word SwiftUI, and we found no published list of which views are
missing. Treat the preview as a fast check of layout and flow, not as proof of how the native
build will look.

The other is Android and Apple Watch, which OpenAI says are not supported for previews. The
documentation gives no date. Some social-media summaries say "coming soon"; we could not find
the original reply from an OpenAI staff member behind that claim.

Work also needs a little care. Starting a new task creates a separate workspace and does not
recover another task's uncommitted changes. Saved VM state is recoverable for up to 7 days
after the last start of a turn or task resume. Commit the project before you walk away from a
task.

## Four prompts to copy

```text
Build me a single-user expense tracker in SwiftUI for iPhone. The first screen shows this
month's total and the last three entries, and a plus button in the top right opens a sheet to
enter amount, note and date. Store entries on the device only and support dark mode. Show me a
preview when it is done.
```

```text
Build a Pomodoro timer in SwiftUI with 25-minute focus and 5-minute break. Put a large
progress ring, start, pause and reset controls, and a haptic or notification when a block ends.
Log focus time by date in a list below. Make it checkable in the preview right away.
```

```text
Build a ten-question personality quiz in SwiftUI where you only tap. One question and two
choices per screen, a progress marker (3/10) at the top, and a result card by score with a try
again button at the end. Keep the questions in an array in the code and do not store answers.
Show me a preview when it is done.
```

```text
The start button in the app you just made sits at the very bottom and is hard to reach. Move
it to the bottom right and make it at least 44 points tall. Check that it does not overlap the
other button, then show me the preview again.
```

## Sources

- OpenAI Help Center, "Using Codex Cloud" (article 20001545), checked 30 December 2026. [help.openai.com](https://help.openai.com/en/articles/20001545-using-codex-cloud)
- OpenAI Help Center, "Using Codex with your ChatGPT plan" (article 11369540), checked 30 December 2026. [help.openai.com](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan)
- OpenAI Developers (@OpenAIDevs) on X, "You can now build and preview iPhone apps from your iPhone", 28 December 2026, with demo video. [x.com](https://x.com/OpenAIDevs/status/2137619257206976604)
- OpenAI Developer Community, "Build and preview iPhone apps from your iPhone", 28 December 2026. [community.openai.com](https://community.openai.com/t/build-and-preview-iphone-apps-from-your-iphone/1450446)
- OpenAI, "Codex Cloud" and "Cloud environments", ChatGPT Learn, checked 30 December 2026. [learn.chatgpt.com](https://learn.chatgpt.com/docs/cloud)
- 9to5Mac, "ChatGPT now lets you prototype iPhone apps right on your iPhone", 28 December 2026. [9to5mac.com](https://9to5mac.com/2026/12/28/codex-cloud-iphone-ipad-app-previews/)
