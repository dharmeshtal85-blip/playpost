# Playpost — internal notes (2026-12-11)

- Live: https://dharmeshtal85-blip.github.io/playpost/ (GitHub Pages, repo dharmeshtal85-blip/playpost)
- Catalogue: 61 games, 8 categories (Word 14, Geography 9, Fandom 8, Logic 7,
  Movies and music 7, Trivia and guessing 7, Rare answers 6, Sports 3).
  Every URL verified HTTP 200 on 2026-12-11; 6 dead/blocked candidates dropped
  (Capitals, Dunkle, Froggle, Grandle, K-Pop Heardle, Weddle, Songless 402, Dangle 403).
- Milepost featured first as "Our game". GA tag G-557F78FHSN shared with Milepost
  property for now (hostname distinguishes; split later if traffic grows).
- Submissions: GitHub Issues link on /submit/ (no backend). Check repo issues for new games.

## How Boost monetisation bolts on later
Foundplay model: free listing, paid sponsored plays. On Playpost:
1. Add a "Sponsored" slot at the top of homepage + category pages (build.py: one
   `sponsored` flag in games.json renders the slot with a Sponsored label).
2. Count outbound clicks: today links go straight out; add a tiny redirect page
   (/go/<slug>/ with GA event) or a free Cloudflare Worker to count plays per game.
3. Sell fixed play bundles (e.g. $5-10 for N counted plays) once daily visitors
   reach ~1,000+. Payment via Razorpay/PayPal (USD from US devs) — needs Dharmesh KYC.
4. Until then: traffic first — SEO pages per game, submit to directories, share via
   Dharmesh's YouTube/Facebook/Instagram/Threads.

## Next steps
- Dharmesh: add Playpost property in Google Search Console + submit sitemap
  (https://dharmeshtal85-blip.github.io/playpost/sitemap.xml), request indexing.
- Grow catalogue toward 100+ games (daily drops = new additions section).
- Own domain later (~Rs 900/yr) once traffic comes; update BASE in build.py + canonicals.
- Consider a daily email/social post of "today's edition" picks.

## 2026-12-11 major upgrade (Foundplay features)
- Play counting: Abacus API, namespace playpost-dharmesh; outbound Play clicks
  fire /hit/<slug> via sendBeacon; homepage Trending chart reads /info for all
  games (sessionStorage cache 10 min), honest real counts, Editor's-picks
  fallback if API down. Game pages show their count when >0.
- Today's drop: 5 games, date-seeded, resets 6 AM Pacific, live countdown.
  Catalogue growth: a daily cron will add new games (set `added` date in
  games.json; Newest additions + RSS sort by it).
- Collections/SEO: /collections/five-minute-games/, /collections/christmas-daily-games/
  (honest winter picks — no Christmas-themed game in catalogue yet),
  /phone-daily-games/, /chromebook-daily-games/, /ai-made-daily-games/
  (only disclosed AI: Milepost, Krillion).
- Creator spotlight (/spotlight/, free while growing), newsletter = RSS
  /feed.xml + mailto subscribe ("The Friday Post"). A Buttondown/Mailchimp
  account by Dharmesh would enable real email capture — replace mailto then.
- German /de/ + Spanish /es/ homepages with hreflang; game descriptions stay
  English with a note.
- Monetisation: /advertise/ Boost $5/20 plays, Boost Plus $15/75, Launch
  $39/250 + homepage sponsored slot. Payments NOT wired — CTA is reserve via
  GitHub issue, honest "payments opening soon". Homepage sponsored slot =
  Milepost house ad labelled "Sponsored — our game" (`sponsored` flag in
  games.json). Wire Razorpay/PayPal when traffic ~1,000/day.
- Share buttons (WhatsApp/X/copy) on homepage + game pages.
