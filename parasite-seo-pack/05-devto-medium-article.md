# Dev.to / Medium article — technical story

Publish on ONE platform first (Dev.to recommended: dev audience, canonical URL support).
Tags: webdev, javascript, seo, showdev. Cover: Playpost OG image (1200×630).
If cross-posting to Medium later, set canonical to the Dev.to URL.

## Title options
1. I built a 70+-game daily directory in 9 languages on $0 hosting — PageSpeed 100
2. Static site, JSON catalogue, 91 pages: how Playpost works under the hood

## Article (copy-paste, edit freely)
# I built a 70+-game daily directory in 9 languages on $0 hosting

I'm Dharmesh, a creator from India. Every morning I play daily games — Wordle,
Connections, geography guessers — across dozens of tabs. So I built
[Playpost](https://dharmeshtal85-blip.github.io/playpost/): one stop for 70+ real
daily games, plus my own game [Milepost](https://dharmeshtal85-blip.github.io/milepost-game/),
a rare-answer road-trip game.

## The architecture is boring on purpose
- One `games.json` catalogue + a Python build script that generates 91 static pages:
  homepage, 70+ game pages, categories, collections, listicles, 8 language homepages.
- Hosted on GitHub Pages: $0, HTTPS, global CDN. PageSpeed 100 desktop / 93 mobile.
- Adding a game = one JSON entry + rebuild + push. A daily cron researches 3–5 new
  daily games, verifies each URL returns 200, and ships the 6 AM Pacific "drop".

## Decisions that mattered
**Original images only.** Each listing uses the game's own og:image/thumbnail fetched
from its site — never AI-generated lookalikes. All listings use the maker's artwork,
with a public claim/removal note for makers.

**Honest numbers.** Trending uses a free counter API and shows real play counts.
They started at 0. Fake player counts would have been easy and wrong.

**SEO per language.** 9 languages, each homepage separately optimised: local search
terms, hreflang, localized FAQ + structured data. Game descriptions stay English
(most daily games are), and the page says so honestly.

**Discover-ready.** `max-image-preview:large`, 1200×630 OG images, IndexNow pings,
sitemap, JSON-LD (WebSite, ItemList, FAQPage, VideoGame) on every page type.

## What I learned
The build took a day. Distribution is the actual project: indexing takes days,
a directory needs makers *and* players (chicken-and-egg), and every community
has its own self-promotion rules that you must respect.

Playpost: https://dharmeshtal85-blip.github.io/playpost/
Milepost: https://dharmeshtal85-blip.github.io/milepost-game/

If you make a daily game, I'll list it free. Feedback welcome — especially on
what would make you bookmark a directory like this.
