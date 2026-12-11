# itch.io — ideas for Playpost (research 2026-12-11)

Dharmesh (2026-12-11): "itch.io ko bhi dhyan mein rakhna, taki isse koi idea
mil sake aur hamari website par koi naya feature add ho sake ya naye games
isse hamari website par upload ho sake." Research only — nothing implemented,
no account created, nothing submitted.

## What itch.io is, and why it works

itch.io (2013, Leaf Corcoran) is an open marketplace/host for indie games:
anyone publishes free, no approval gate, browser (HTML5) games play on the
project page, creators set their own price (free / pay-what-you-want /
minimum price) and their own revenue share to itch (0–100%, default 10%).
Discovery + community sit on top of that open catalogue. The features that
actually drive its success:

1. **Tags + browse filters** — every project carries a genre + up to 10 tags;
   browse pages filter by tag, price, platform, input, etc. Long-tail tags
   are how obscure games get found, and each tag page is an SEO landing page.
2. **Collections** — users build public collections (themed lists) of games;
   collections themselves are browsable/shareable, so curation by users
   becomes free discovery for creators.
3. **Game jams** — built-in jam hosting (theme, deadline, submissions,
   voting/ranking). Jams are itch's biggest traffic engine: thousands of new
   games + players arriving together, repeatedly.
4. **Devlogs** — per-project update posts; followers get notified. Turns a
   static game page into a returning-audience channel, no separate blog.
5. **Follow creators / library** — follow a maker, get their new releases;
   bought/claimed games sit in a personal library.
6. **Ratings + comments/community board** per project — social proof and
   feedback loop on the page itself.
7. **Pay-what-you-want + tips, sales, bundles** — flexible monetisation;
   bundles (many games, one price, e.g. charity bundles) create event spikes.
   Creator-friendly framing ("you choose the split") builds creator loyalty.
8. **Random / discovery surfaces** — newest, top-rated, featured, tag pages,
   recommendations; constant fresh inventory from open publishing.

Key difference from Playpost: itch **hosts** the games and has accounts,
payments and a backend. Playpost is a **directory** (outbound links only,
static GitHub Pages, no accounts/backend). So copy the discovery/community
ideas, not the hosting/store parts.

## What Playpost already has (don't rebuild)

71 games / 8 categories, search, Surprise-me (random), Trending (real
Abacus play counts + upvotes), favourites + recent plays (localStorage),
Today's Drop (6 AM Pacific, countdown), collections/SEO listicles,
creator spotlight page, Friday Post newsletter (RSS + mailto), share
buttons, sponsored/Boost slot, 9 languages. games.json fields today:
name, slug, url, category, description, how, minutes, input, phone, free,
added, pick, ours, sponsored, ai/ai_note. **No tags field, no creator field.**

## Adaptable now (static site, no backend) — ranked

### Top 5 (impact / effort)

1. **Tags + filter browse** ⭐ highest impact, low effort
   Add `tags` (3–6 per game: e.g. `wordle-like`, `5-minutes`, `no-signup`,
   `streak`, `multiplayer-guess`, `map`, `music`) + `creator` name to
   games.json; generate `/tags/<tag>/` pages + filter chips on homepage
   (client-side filter over existing cards). Each tag page = new SEO landing
   page ("daily games like Wordle", "5 minute daily games") and better
   browsing than 8 broad categories alone. Pure build.py work.
2. **Devlog = "Drop diary / What's new"** — high impact, very low effort
   itch devlogs keep followers coming back. Playpost version: a dated
   `/updates/` page auto-generated from `added` dates (each daily drop =
   one entry, newest first) + same content into RSS feed.xml. Gives Google
   fresh dated content daily, gives returning users a reason, feeds the
   Friday Post newsletter. No backend.
3. **Shareable user collections ("My morning set")** — medium-high, low-medium
   itch collections, static version: favourites already exist in
   localStorage (`pp_favs`); add "Share my set" that encodes favourite slugs
   in a URL (`/set/?g=wordle,globle,...`) rendering that list with Play
   buttons + copy/WhatsApp share. Viral loop, zero backend. Later, with a
   backend, collections become public/account-based like itch.
4. **"Follow a game" reminders without accounts** — medium, low
   itch follow = notifications. Static version: per-game "Remind me" =
   add-to-calendar (.ics download, daily at drop time) + browser
   Notification permission for Today's Drop where supported. Plus a
   "My shelf" view: favourites + recent + played-today checkmarks +
   streak calendar (localStorage) — the library idea, account-free.
5. **Creator pages** — medium, low-medium (needs data entry)
   Add `creator` + optional creator link to games.json; generate
   `/creators/<name>/` listing their games. Spotlight already exists;
   creator pages make it systematic, give makers a reason to link back to
   Playpost (backlinks!), and set up "follow creator" later. Start with
   makers we can verify from the game's own site; leave blank if unknown —
   never invent a creator name.

### Also doable now (smaller)

- **Star ratings** via the existing Abacus counter pattern (one vote per
  browser in localStorage, like upvotes) — social proof on cards/pages.
  Watch for gaming; honest counts only.
- **Comments** without backend: GitHub Discussions/giscus embed per game
  page (needs Dharmesh to enable Discussions on the repo) — or keep
  feedback via GitHub Issues. giscus = real comments, free, no server.
- **"Bundle" framing**: themed packs as collections with a play-all
  checklist ("Sunday bundle: 7 games, 30 minutes") — collections already
  exist; bundle = collection + progress ticks (localStorage).
- **Pay-what-you-want tip jar** for Playpost itself (Ko-fi/PayPal.me link)
  once traffic exists — itch lesson: let fans pay voluntarily, keep games
  free. Needs Dharmesh's payment account; not before traffic.
- **Boost, itch-style framing**: when Boost payments wire up, copy itch's
  creator-friendly language ("you choose", transparent split) — trust is
  why creators stay on itch.

## Later (needs backend / domain / accounts)

- **Real accounts + library + follow creators with email/push** — needs
  backend + own domain; only after traffic justifies it.
- **Public user collections + collection following** (itch-style) — backend.
- **Game jam on Playpost** — itch's killer feature, adapted: "Playpost
  Daily Jam": invite indie makers to build a daily game in a weekend,
  submissions via GitHub issue/form, winners featured in Today's Drop +
  spotlight. Feasible as an event page + manual curation even static, but
  only worth it once Playpost has an audience makers want. Park until
  ~1,000 daily visitors; then it's a growth event, not a feature.
- **Sales/bundles with real payments, creator payouts** — payments + KYC +
  legal; Boost first, this much later if ever.
- **Hosting games ourselves** — NO. Directory model is Playpost's legal/
  cost advantage; do not become a host.

## Milepost on itch.io — yes, pack is ready

`~/workspace/milepost-site/global-launch-pack/` already has
`milepost-itch-crazygames.zip` (index.html only) + `cover-630x500.jpg`
(itch's recommended cover size) + copy/tags in README-GLOBAL-LAUNCH.md.
Verified against current itch rules (web research 2026-12-11):

- Publishing is free; HTML game = ZIP with `index.html`, tick "played in
  the browser", mobile-friendly on, price $0 / no payments (browser games
  take donations only anyway). Limits (1,000 files / 500 MB) are no issue.
- **AI disclosure is mandatory in spirit and increasingly enforced**:
  fill the AI Disclosure section honestly (AI-assisted code/art/text).
  Mass-produced AI pages with minimal human involvement are treated as
  spam — Milepost is one directed, tested game, so disclose and it's fine.
- New projects go through an indexing review (generally a few business
  days) before appearing in browse/search; direct link works meanwhile.
- Tags: up to 10, prefer itch's suggested tags, don't tag own name/title.
  README pack tags (puzzle, daily, trivia, word-game, casual,
  singleplayer) fit; add e.g. `browser`, `html5` only if suggested.
- Needs Dharmesh's own free itch account + sign-in (never password in
  chat). Nothing submitted yet — his earlier choice (itch first / both /
  Product Hunt) is still pending.

## itch.io games as Playpost daily-drop candidates — yes, with a strict filter

Most itch games are **not** daily games (one-off jam/prototype/commercial
releases), so itch is a candidate *source*, never a bulk import. Filter for
the daily drop (in addition to existing rules):

1. **Real daily cadence**: page explicitly says new puzzle daily, same for
   everyone, date-seeded/reset stated — verify on the page, and prefer
   games with an archive/streak (sign of a maintained daily).
2. **Free + browser-playable + phone-friendly**, no download/account wall.
3. **Link target**: prefer the maker's own site if the daily game lives
   there (itch page often points to it); otherwise link the itch project
   page. Outbound link only — never embed/host.
4. **Thumbnail rule unchanged**: only the game's own original image (itch
   cover image is the maker's own — usable as the original; credit maker
   on the game page). No Muse/procedural thumbnails.
5. **Quality/spam filter**: itch has many Wordle clones and AI-generated
   daily pages. Skip clones of games already listed, skip pages with no
   real gameplay/description, skip anything that looks mass-produced.
   Original description/how-to-play in our words, as always.
6. **Timing rule unchanged**: candidates enter only via the single daily
   drop (06:00 America/Los_Angeles), max a few per drop, mixed with
   non-itch finds so Playpost doesn't become an itch mirror.

Example candidates spotted in research (NOT verified/added — check each
against the filter at drop time): Linky Words Daily, Hatchwords, Tictric,
Harbor Daily Puzzles, Wordfold. Several daily games on itch are hubs/clones
of NYT formats — apply filter #5 hard.

## Sources (checked 2026-12-11)

- https://webiano.digital/knowledge-base/gaming/pc-gaming/itch-io/
- https://luvtools.com/itch-io
- https://playtested.guide/make-games/guides/publish-on-itch-io/
- https://portalready.world/portals/itch-io/
- https://veilwrightstudio.com/journal/does-itch-io-allow-ai-generated-games/
- https://itch.io/games/html5/tag-word (daily games exist on itch, mixed quality)
