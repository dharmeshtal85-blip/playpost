# Maker outreach assets (2026-12-17)

Goal (Dharmesh): makers promote Playpost themselves, instead of us chasing
promotion on their turf. Everything below is permission-based: send only to
makers who submitted/claimed a listing, replied to us, or publicly invite
contact. Always disclose who we are. No bulk unsolicited blasts, no fake
fan accounts, no incentivised clicks/votes.

Live kit: https://dharmeshtal85-blip.github.io/playpost/makers/
- Badge: /badge/ (personalised, ?game=<slug> pre-fills)
- Widget: /widget/ (game card or today's 5; iframe fallback /embed/)
- Share kit: /share-kit/ (X/Threads/Bluesky/WhatsApp + share card PNG)
- Referral: /refer/ (?ref=<slug> counted once/session, honest totals)
- Press kit: /press-kit/ (fact sheet, boilerplate, logos, templates)

## 1. Thank-you after listing (GitHub issue reply / email)

> Your game is live on Playpost: [listing link]
>
> If you want your players to find their next daily game (and new players to
> find you), the free maker kit has a badge for your finish screen, an embed
> widget, ready-made posts and your referral link:
> https://dharmeshtal85-blip.github.io/playpost/makers/?game=[slug]
>
> No obligation — listing stays free either way. Corrections or removal any
> time via this thread.

## 2. Claim invitation (maker of an already-listed game, public contact only)

> Hi [Name], I run Playpost, a free directory of daily games. Your game
> [Game] is listed here: [listing link] — we link straight to your site and
> use your own artwork.
>
> If anything is wrong, tell me and I will fix or remove it. If it looks
> right, you can claim the listing and grab a free badge/widget for your own
> site: https://dharmeshtal85-blip.github.io/playpost/makers/?game=[slug]

## 3. Spotlight invitation (makers who shared badge/widget/post)

> Thanks for putting the Playpost badge/widget on [site] / sharing your
> listing. We run a free creator spotlight for listed makers — a short story
> about who built the game and why, linked from the homepage while it runs.
> Want in? Reply with 3–4 lines about making [Game] and I will draft it for
> your approval before anything goes live.

## 4. Fellow-maker invite (for makers to send, also in /refer/ + /press-kit/)

> Hi [Name] — my daily game just got listed free on Playpost (a directory of
> 650+ daily games, drops twice a day). Yours would fit right in:
> https://dharmeshtal85-blip.github.io/playpost/submit/ — two minutes, no
> fee. The badge/widget kit is handy too:
> https://dharmeshtal85-blip.github.io/playpost/makers/

## Tracking

- Badge/widget/share/referral links carry `utm_source=maker_*` +
  `ref=<game-slug>`; GA shows the source, Abacus `ref-<slug>` shows the
  honest once-per-session visit total (maker can check on /refer/).
- Submissions arriving via a maker link include "Referred by" in the GitHub
  issue body (stored locally as pp_ref) — thank that maker, spotlight queue.
- Judge success by: badges/widgets placed, maker posts, referred submissions,
  ref visits — not by promised visitor numbers.
