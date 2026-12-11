# Dr. Kim's Lab

English notes on social-science statistics, AI workflows, and psychology.
Live site: https://kimhg0000.github.io/drkim-lab/

A static publication: Markdown in `posts/`, a small generator, and a hand-built
editorial design system. No framework, no tracker, no sponsored posts.

## Design system

- **Type**: Newsreader (display + body serif, optical sizing), Inter (interface),
  JetBrains Mono (meta, tags, prompt blocks). All self-hosted, latin subset.
- **Colour**: warm paper `#FBFAF7` and ink `#14130F` in light; near-black and warm
  ivory in dark; one brass accent plus a colour per section (brass / teal / plum).
  Every token lives in `:root` and `html[data-theme="dark"]` in `assets/css/site.css`.
- **Home**: sticky hairline masthead, featured-note hero with cover art, stat strip,
  filterable archive (`All / AI Workflows / Statistics / Psychology` + quick filter),
  three section cards, RSS band, full footer.
- **Article**: reading-progress rule in the masthead, sticky scroll-spy TOC with its own
  progress meter (collapsible `<details>` on mobile), drop cap, numbered `h2`s, prompt
  templates that wrap and copy, tables that break out of the measure, author card,
  horizontal "read next" card, pager.
- **Search**: `⌘K` / `Ctrl K` / `/` opens a command-style overlay over a build-time
  JSON index (title, deck, section, tags, date, reading time).
- **Covers**: `tools/make-covers.py` draws them with Pillow from the site's own fonts
  (Pillow keeps this reproducible without a browser).

## Build

    pip install -r requirements.txt
    python3 build.py

Output lands in `docs/`, which GitHub Pages serves from the `main` branch
(Settings → Pages → Source: Deploy from a branch → `main` / `/docs`).

## Add a post

1. Create `posts/your-slug.md` with front matter:

```
---
title: "A title that says what the piece delivers"
slug: your-slug
deck: "One or two sentences for cards, search results, and the RSS feed."
category: ai-workflows     # ai-workflows | statistics | psychology
date: 2026-12-20
image: assets/img/og-your-piece.png      # 1200×630 social card
cover: assets/img/cover-your-piece.jpg   # 1200×750 card/cover art
cover_alt: "What the cover shows"
hero: assets/img/fig-your-figure.png
image_alt: "What the figure shows"
tags: tag one, tag two
---
```

2. Write the body in Markdown. `h2` sections are auto-numbered, listed in the
   sticky "On this page" rail, and highlighted as you scroll. Fenced code blocks
   get a label and a copy button; `text` blocks render as prompt templates.
3. Callouts:

```
::: note Optional title
A styled aside. `note`, `tip`, `warning`, `source` variants exist.
:::
```

4. Reference images with `{{ROOT}}assets/img/...` so the same path works from
   `/` and from `/posts/<slug>/`.
5. Run `python3 build.py`.

## QA

    python3 tools/verify.py          # local docs/, desktop + phone, light + dark
    python3 tools/verify.py --live   # the GitHub Pages URL

Checks horizontal overflow, broken images, empty links, section filter, quick
filter, search overlay, theme toggle, TOC scroll-spy, copy buttons and console
errors. Screenshots land in `../qa-drkim-lab/`.

## Layout

    posts/            Markdown sources
    assets/           css, js, fonts, images (copied verbatim into the build)
    tools/            cover renderer (Pillow) and QA pass (Playwright)
    docs/             generated site (GitHub Pages serves this)

## SEO / monetisation switches

`build.py` → `SITE`: set `gsc_verification` (Search Console HTML tag) and
`adsense_client` (`ca-pub-...`). The AdSense script, `ads.txt` record, sitemap,
RSS, canonical URLs, OpenGraph/Twitter cards, JSON-LD (Article + BreadcrumbList)
and the search index are all generated from that one dictionary. When a custom
domain is connected, change `SITE['url']` and rebuild.
