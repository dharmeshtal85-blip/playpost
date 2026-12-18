# Playpost

Every daily game. One stop. A directory of free daily games, live at
https://dharmeshtal85-blip.github.io/playpost/

## Add a game

1. Add one entry to `games.json` (name, slug, url, category, description, how,
   minutes, phone, free). Write the description in your own words.
2. Verify the URL resolves: `curl -I -L <url>`
3. Rebuild: `python3 build.py`
4. Commit and push to `main`. GitHub Pages serves the new version in about a minute.

Categories live in `CAT_COLORS` / `CAT_BLURB` in `build.py` — add a new category
there first if a game needs one. Mark a game `"pick": true` for Editor's picks,
`"ours": true` for our own game (Milepost).

New game fields: `input` (phone/keyboard/both), `added` (YYYY-MM-DD, drives
Newest additions, Drop Diary + RSS), `tags` (3–6 slugs from `TAG_INFO` in
build.py — add a TAG_INFO entry first for a new tag; include `five-minute`
if minutes ≤ 5 and `phone-friendly`/`keyboard` by input), `sponsored`
(bool), `maker` (ONLY when verified from the game's own site — drives
/creators/ pages; never invent), `ai` + `ai_note` (only when the maker discloses AI use). Homepage
features: Most loved (real Abacus plays+upvotes, namespace
playpost-dharmesh; candidates = picks + newest), Today's drop (6 AM
Pacific), browse-by-tag, Creator spotlight, The Friday Post RSS. Extra
pages: /tags/ + /tags/<tag>/, /diary/ (+ /diary/feed.xml), /advertise/,
/spotlight/, collections + phone/chromebook/AI list pages, /collection/ (shareable
sets via ?list=slug,slug), /today/ (dated daily-games page), /creators/
+ per-maker pages, homepage My Shelf (streak/played-today in localStorage
pp_played/pp_visit_days, .ics daily-drop reminder) — all generated
by build.py. Tag/category pages sort most-loved-first client-side
(≤24 cards; bigger tag pages keep catalogue order).

## Thumbnails
Thumbnails live in `assets/thumbs/<slug>.webp` (640x400 WebP). RULE (Dharmesh, 2026-12-11): ONLY the game's own original image — never our own illustration. Source order, all from the game's own domain: og:image/twitter:image preview, site logo/header art, manifest/apple-touch icon (largest), game icon SVG, favicon. Small icons are centred over a blurred fill derived from the image itself. `fetch_thumbs.py` gets og images; sources are recorded per slug in `thumbs_manifest.json` (status `og`/`original`). `make_thumbs.py` (procedural illustration) is RETIRED for listings — do not use it for game thumbnails. If a game truly has no original image on its domain, use a plain dark tile with only the game's name in text (status `name-only`) and flag it to Dharmesh. After adding a game: fetch its original image the same way, update the manifest, then `python3 build.py`.

## Layout v3 (2026-12-11)
Dark gaming layout modelled on modern game-directory homepages: slim sticky
header (Browse/Submit/Advertise + search icon), dense 3-column card grids on
mobile, 4-column category image tiles, heart favourites (localStorage
`pp_favs`, "Your favourites" section), Trending mosaic (big Sponsored house
card + rank badges, All/Phone-friendly filter, Most played / Most upvoted /
Newest sort — real all-time Abacus counts, no fake time windows), "Never miss
a drop" Friday Post email card (mailto confirm + RSS), 2-column FAQ accordions.

## Languages (2026-12-11)
Localized homepages: English `/`, Deutsch `/de/`, Español `/es/`, हिन्दी
`/hi/`, Português `/pt/` (pt-BR), Français `/fr/`, Italiano `/it/`,
Nederlands `/nl/`, 日本語 `/ja/`. Each is optimized separately: localized
title/meta/keywords with local search terms (e.g. DE "tägliche Spiele",
ES "juegos diarios"), OG locale, FAQ + FAQPage JSON-LD, hreflang across all
language homepages (+ x-default), language switcher in header/footer, and
working search / Surprise me / Today's drop countdown / Trending counts.
Data + builder live in `i18n.py` (exec'd by build.py). Game names/descriptions
stay English with a localized note — most daily games are in English.
Per-game-page translation (61 games x 8 languages) is a later phase.

## Maker promotion kit
`/makers/` hub, personalised `/badge/` generator, `/widget/` embed
(`assets/widget.js` + generated `assets/widget-data.json`, iframe `/embed/`),
`/share-kit/` ready posts + share card, `/refer/` referral links with honest
Abacus `ref-<slug>` counts, `/press-kit/`. Code: `maker_kit.py` (exec'd by
build.py). Outreach templates: `maker-outreach.md` — permission-based only.

## Listing free, paisa sirf Boost se (Dharmesh, 2026-12-18 17:13 IST)
Listing is always free; the only paid option is Boost/sponsored promotion
($5/20, $15/75, $39/250 counted plays). Catalogue crossed 1,000 on
2026-12-18 (1,092 games). Free drops continue normally (20 games/drop).
Boost payment not wired yet — PayPal Business chosen, bank link + KYC
pending with Dharmesh; site copy says payments opening soon, reserve via
GitHub issue. (Supersedes the earlier 1,000/1,200 paid-listing rules.)
