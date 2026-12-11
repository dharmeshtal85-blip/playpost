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
