# Playpost Daily — internal notes (2026-12-11)

## PRIMARY NAME — Playpost Daily (Dharmesh, 2026-12-18)
"Play post daily Naam rakhna Hai... kyunki hamen domen bhi to lena hai" —
primary site/brand name is **Playpost Daily** so the Google site name matches
the future domain **playpostdaily.com** (domain NOT bought yet; buy later from
maker revenue — do not prompt purchase now). "Playpost" is the short/alternate
name (alternateName first entry). Root homepage, /playpost/, all 8 language
homepages, manifest (name + short_name "Playpost Daily"), og:site_name,
application-name, header/footer wordmark, About/press/maker kit carry the
primary name; body copy may still say Playpost for short. Logo updated
2026-12-18 (Dharmesh: same stamp emblem, add DAILY): emblem now reads
PLAYPOST DAILY top+bottom. Master assets/playpost-daily-logo.png, profile
assets/playpost-daily-profile.png (round-crop safe), transparent
assets/playpost-daily-logo-transparent.png for reels/photos. All promotion
reels/photos must carry the Playpost Daily name + this logo.

## LISTING FREE, PAISA SIRF BOOST SE — CURRENT RULE (Dharmesh, 2026-12-18 17:13 IST)
"Listing free rakho, paisa sirf Boost se lo" — supersedes the earlier
2026-12-18 1,000-game paid-listing rule and the 2026-12-17 1,200-game rule.
Catalogue crossed 1,000 on 2026-12-18 afternoon (big drop 974 -> 1,092).
Listing is ALWAYS free; the only paid option is Boost/sponsored promotion
($5/20, $15/75, $39/250 counted plays). Free drops continue normally
(20 games/drop, both drops). Payment NOT wired yet: PayPal Business is the
chosen route, Dharmesh's PayPal account is ready but bank account is NOT
linked and KYC is pending — no payment button until that is done; site copy
says Boost payments opening soon, reserve via GitHub issue/email. Maker
submission rule: a new manual submission is reported FIRST in main chat.

- Live: https://dharmeshtal85-blip.github.io/playpost/ (GitHub Pages, repo dharmeshtal85-blip/playpost)
- Catalogue: 61 games, 8 categories (Word 14, Geography 9, Fandom 8, Logic 7,
  Movies and music 7, Trivia and guessing 7, Rare answers 6, Sports 3).
  Every URL verified HTTP 200 on 2026-12-11; 6 dead/blocked candidates dropped
  (Capitals, Dunkle, Froggle, Grandle, K-Pop Heardle, Weddle, Songless 402, Dangle 403).
- Milepost featured first as "Our game". GA tag G-YPFSQHQY8Q shared with Milepost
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

## Upload timing rule (Dharmesh, 2026-12-11 17:16 IST)
"foundplay.io website jaise ek hi time par upload time rakho" — new games upload ONLY at the single daily drop time 06:00 America/Los_Angeles (19:30 IST winter), like Foundplay. No ad-hoc daytime additions. (10 games added 2026-12-11 afternoon at his earlier "or game upload kar dena" stay; from now only daily drop.)

## itch.io ideas (Dharmesh, 2026-12-11)
Full research: ITCH-IDEAS.md (same folder). Top ideas: tags+filter browse,
devlog-style drop diary (/updates/ + RSS), shareable favourite-set URLs,
follow/remind without accounts + my-shelf streaks, creator pages.
Milepost itch pack ready in ~/workspace/milepost-site/global-launch-pack/
(AI disclosure bharna hai, account Dharmesh ka lagega). itch games daily-drop
candidates ho sakte hain lekin strict filter ke saath — zyadatar itch games
daily nahi hote; sirf verified daily cadence, original thumbnail, outbound
link, single daily-drop time par hi.

## Launch checklist 19 fixes (2026-12-11)
Privacy /privacy/ + Terms /terms/ + custom 404.html added (sitemap 128). Cookie consent: GA Consent Mode v2 basic — analytics_storage denied by default, banner Accept/Decline, choice in localStorage pp_consent, footer Cookie settings reopens. Tradeoff: GA counts will be lower (only consenting users get cookies; cookieless pings still sent). UPDATE 2026-12-13: GA4 hit 0 on 12-13 Dec because almost nobody taps Accept, so consent defaults are now region-based (Google Consent Mode region list): analytics_storage GRANTED by default outside EEA/UK/CH, DENIED only for EEA+GB+CH region codes; banner still shows everywhere, stored pp_consent/mp_consent choice (granted OR denied) overrides the regional default, Decline sets denied. Same fix on Milepost. Do not revert to global denied. Contrast: --faint #6d7f9c→#8498b5. Newsletter form honeypot+email validation. Tag page titles made unique vs categories. OG/icon PNGs quantized (og 610KB→259KB).
Milepost same day: privacy/terms/404, consent mp_consent, orange button text white→#2b1408 (2.59:1→6.72:1). WARNING: Milepost index.html consent/banner/footer edits are deploy-only — re-apply after any artifact export (like verification meta + Discover robots).

## Growth batch 2 (2026-12-11 evening, Dharmesh: "player badhane ka idea
sochte raho aur apply turant karo")
Implemented from ITCH-IDEAS.md top-5 remainder:
- Shareable collections: /collection/?list=slug,slug&name=... renders the
  set + share (WhatsApp/X/copy); picker on same page to make your own;
  homepage favourites get "Share my set" buttons (ppShareSet).
- My Shelf (homepage): streak (pp_visit_days + pp_played), played-today
  ticks, "X of today's drop played" progress + checkmark chips for the
  5 drop games, favourites count. Day key = Pacific drop day (6 AM PT
  cutoff, ppDayKey). Calendar reminder: ppReminder() downloads .ics,
  daily 06:00 America/Los_Angeles with VTIMEZONE (DST-safe), 15 min.
  Play clicks anywhere record pp_played[day] via global data-play handler.
- Creator pages: `maker` field in games.json, verified makers only
  (23 games, 11 makers: NYT 7, LinkedIn 6, GeoGuessr 2, Dharmesh/Milepost,
  kp/Krillion, Oisin McKnight/Boreen, Merriam-Webster/Quordle,
  Britannica/Octordle, OEC/Tradle, NBPA/Poeltl, Tom J. Watson/Wikitrivia).
  /creators/ index + /creators/<maker>/ pages; game pages show
  "By <maker>" link + facts row. Unknown makers left blank — never invent.
- /today/ SEO page: "daily games today" title/keywords/FAQ schema, dated
  client-side, same seeded drop as homepage, most-loved picks, category
  tiles, reminder + collection CTAs.
Sitemap 142 URLs. GA/consent/hreflang (10 on language homes)/thumbnail
rule untouched. All inline JS node --check clean (408 scripts).

## Growth backlog (next ideas, apply as traffic/tools allow)
1. Star ratings via Abacus (one vote/browser, like upvotes) — social proof.
2. Comments via giscus/GitHub Discussions (needs Dharmesh to enable
   Discussions on repo) on game pages.
3. "Bundle" themed packs with play-all checklist (collection + ticks).
4. Daily drop share card: auto image/text of today's 5 for WhatsApp/X.
5. Streak milestone badges on shelf (7/30 days) + share streak.
6. Maker claim flow -> verified badge + maker link-back (backlinks).
7. Playpost Daily Jam (itch-style) once ~1,000 daily visitors.
8. Tip jar (Ko-fi/PayPal.me) once traffic exists; Boost payments first.
9. Email capture real (Buttondown account by Dharmesh) replacing mailto.
10. Per-game "remind me" + browser notifications for drop (opt-in).
11. itch.io Milepost listing (pack ready, needs his account) + Product
    Hunt launch next week (account age) — parasite pack in parasite-seo-pack/.
12. Own domain (~Rs900/yr) when traffic justifies; then accounts/follow.

## Growth batch 3 (2026-12-11 evening, same "socho aur turant lagao" order)
- Streak milestone badges on My Shelf: First play, 3/7/14/30/100-day streak
  (best streak from pp_visit_days + pp_played, local only), earned = lime,
  locked = dashed, "next badge" hint line. ppBadges()/ppBestStreak() global.
- Share my streak (WhatsApp/X/copy): Wordle-style 🟩/⬜ grid of today's
  drop + streak count, links /today/. ppShareText() global helper.
- Share today's 5 (WhatsApp/X/copy) under Today's Drop on homepage and
  under Today's five on /today/ (with played count there).
Backlog items 4 (drop share) and 5 (badges+share streak) done; next:
star ratings, bundle packs, maker claim flow. All 405 inline scripts
node --check clean.

## Growth batch 4 (2026-12-12, Dharmesh: "Kuchh naya ho to website per upload kar sakte ho")
- Star ratings on every game page: 1-5 stars, one vote/browser
  (pp_ratings localStorage), Abacus counters <slug>-r1..r5 (one counter
  per star value; average = weighted mean). Honest avg+count shown,
  "No ratings yet" at zero. NO aggregateRating schema (avoid fake).
- Themed bundles: /bundles/ index + weekend-word (6), geography-tour (6),
  2-minute-coffee (5), each original copy, FAQ schema, share buttons,
  play checklist ticking from pp_played. Christmas collection linked.
- Drop share-card: canvas 1080x1080 PNG of today's 5 (logo + original
  thumbnails + names), navigator.share files or download; button on
  homepage drop + /today/ (ppDropCard, window.PP_DROP).
- "New this week" homepage strip: added within last 7 Pacific days,
  client-side, newest first, hidden when empty.
- "Play 3 quick games" playlist: 3 random <=5-min games, distinct
  categories preferred, saved for today (pp_playlist), checklist ticks,
  reshuffle button. Surprise-me now avoids recently played games.
Backlog done: 1 ratings, 3 bundles, 4 share card. Next: giscus comments
(needs Discussions on), maker claim badge, Daily Jam at traffic.

## Maker submission system (2026-12-14, Dharmesh: "Log game upload kare esa kuch karna thik hai")
- /submit/ upgraded: 2-min form (name, URL, category, description, minutes,
  phone, maker name/email optional, honeypot) -> prefilled GitHub issue;
  mailto fallback auto-filled. Rules on page: free daily game, own game,
  original thumbnail fetched by us, next 6 AM Pacific drop, listing always free (2026-12-18 decision),
  Boost paid promotion labelled Sponsored.
- Homepage big "Submit your game — free" CTA + footer Makers links +
  creators page CTA.
- /badge/ "Listed on Playpost" embed HTML (logo pill linking back) with
  copy button — backlink engine for makers.
- /submit-your-daily-game/ developer SEO page + FAQ schema.
- Daily drop cron already checks GitHub issues for submissions daily —
  add legitimate ones in that drop with tags + original thumbnail.

## Growth batch 5 (2026-12-17, Dharmesh: "Foundplay jesa kuch karo")
Gap checked live: Foundplay 5,015 games / 16,261 players-week / 144-game drop
vs Playpost 106 daily games. No copied games/content; legal feature parity:
- Real 48h trending: date-bucketed Abacus play counters (<slug>-dYYYYMMDD,
  Pacific day, counting from 2026-12-17), homepage "Trending 48h" sort +
  new /trending/ chart (newest 18 ranked by 48h plays, honest zero state).
- Player level on My Shelf (levels from total games played, progress bar),
  honest catalogue stat strip in hero (games/phone/quick/sections).
- /games/ browse filters: search, section, phone/keyboard, <=2/<=5 min,
  new this week, sort newest/quickest/A-Z, live count.
- Game pages: next-game link, maker claim/correct + broken-link report
  (prefilled GitHub issues), similar games by shared tags.
- Next-drop local time + reminder button; PWA install prompt + service
  worker (network-first, offline fallback). Privacy updated for date counters.

## Big catalogue batch (2026-12-17, Dharmesh: "hamare me bhi game jyada karo")
- 41 verified daily games added in one batch at his explicit order (exception to
  single-drop timing): catalogue 106 -> 147. All URLs HTTP 200 checked same day,
  original thumbnails only (og/icon from each game's own domain, manifest updated).
- Future daily drop size raised: 8-10 games per drop (was 3-5), quality first —
  never pad with non-daily/unverified games. Drop time unchanged 06:00 Pacific.

## Growth push (2026-12-17 night, Dharmesh: visitors must keep rising)
- Homepage performance: category sections now preview top picks/newest 12
  with View-all links (full lists remain /games/ + category pages); homepage
  HTML 1.21 MB -> ~0.50 MB, images 697 -> 151, gzip ~131 KB -> ~70 KB.
  Cards use content-visibility:auto. Homepage ItemList schema trimmed to
  featured picks/newest; WebSite SearchAction -> /games/?q= (browse search
  now reads q param).
- New original SEO landing pages: /no-sign-up-daily-games/ (catalogue
  records free/no-sign-up only), /games-like-connections/,
  /games-like-worldle/, /linkedin-games-alternatives/ (official LinkedIn
  titles labelled, then no-sign-up alternatives, non-affiliation stated),
  /collections/two-minute-games/ (minutes<=2 only). Linked from homepage
  Popular searches; all in sitemap (747 pages).
- Share links (sharebar, ppShareText, ppShareSet) now carry
  utm_source=playpost_share&utm_medium=social&utm_campaign=daily_game_share
  so GA attributes shared/social visits instead of Direct.
- Promotion coordination sent to Playpost Promotion chat with per-platform
  UTM pattern (utm_campaign=dec18_growth) and the 5 new page angles.
  No visitor count promised — legal growth only.
- Backlinks refreshed: GitHub profile README 106 -> 654 games + no-sign-up
  page link (UTM github/profile); Milepost cross-links 71 -> 654 games
  (UTM milepost/crosslink), live verified.
- Directory submissions for Milepost (game directories accept a game, not
  Playpost the directory): GitHub issues opened AdoryVo/lists#326 and
  aukspot/dles#237 with maker disclosure. Form-based directories still to
  submit via browser: relaydle.com/submit, dlelist.com/submit,
  dailydle.org/submit, dlearena.com/submit-a-game, dlecentral.com/submit,
  gamehub.ignlab.net/submit (all free; some ask email). Dev.to article is
  stale (106 games, broken /submit.html link) — update via browser.
- Directory research addendum: best Playpost-itself target is
  wordleverse.net/submit (Compilations category is for directories/portals;
  also submit Milepost separately). Milepost form batch: playlin.io/submit,
  tally.so/r/mOKOea (The Dles), dles.gg/submit-game, dailydle.org/submit,
  dailies.games/submit, todaysdailies.com/submit, bestdaily.games/submit,
  relaydle.com/submit (listing only, NOT the rail), dlelist.com/submit,
  gamehub.ignlab.net/submit. GitHub issue guilyx/awesome-daily-minigames#249
  opened (Milepost + Playpost hub ask). Product Hunt: account first (1-week
  wait), launch later; Indie Hackers product page free. Skip SaaSHub/Uneed
  until own domain; no Show HN for Playpost (directories off-topic there).

## Maker promotion kit (2026-12-17 night, Dharmesh: "Log hamari website per promotion karen")
- /makers/ hub + 10-min checklist; /badge/ upgraded to personalised generator
  (game picker ?game=slug, dark/light/lime/card, HTML+Markdown+SVG, ref tag);
  /widget/ embed generator (game card or today's 5, dark/light, JS + iframe
  /embed/ noindex) backed by assets/widget.js + assets/widget-data.json
  (regenerated each build, same Pacific drop seed as homepage);
  /share-kit/ ready posts (4 angles, X/Threads/Bluesky/WhatsApp intents,
  maker disclosure baked in) + 1200x630 share-card PNG from game's own thumb;
  /refer/ player + fellow-maker links, honest Abacus ref-<slug> count
  (once/session, global ?ref handler in page(), pp_ref stored locally and
  credited in submission issue body); /press-kit/ fact sheet/boilerplate/
  logos/outreach templates. Fair-play rules on every tool page (own channels,
  disclosure, no fake votes/plays, no traffic promises).
- Entry points: footer Makers column, homepage maker feature, every game
  page "Maker? Promote this listing", submit page next-steps, creators CTA.
- Privacy (referral counters) + Terms (badge/widget licence) updated 17 Dec.
- Outreach copy for Dharmesh: maker-outreach.md (permission-based only:
  submitted/claimed/public-contact makers; thank-you, claim, spotlight).
- Sitemap 752 pages. Kit code in maker_kit.py (exec'd by build.py).

## Engagement fix (2026-12-19, Dharmesh: GA avg engagement 8s, -52.71%)
Directory reality: visitors click out to play on makers' sites, so GA
engagement time is naturally low; no fake timers/delays added. Real fixes:
- Homepage today's-drop progress strip above Trending (ring n/5, tick chips,
  next unplayed game) surfacing the My Shelf checklist that was far below.
- "Back for more?" banner: pp_last_out (slug/name/ts in localStorage, set on
  every data-play click) -> on return (back button pageshow / tab
  visibilitychange, no reload) suggests next unplayed drop game (else Play-3,
  else same category, else quick game) with direct Play + Details + dismiss.
  Shelf/Play-3/strip all re-tick on return.
- GA events: play_click (game_slug/game_name/link_url, beacon) on every
  outbound Play, return_next_shown, next_game_click — engagement now
  measurable per game. Privacy page updated for pp_last_out.

## Christmas snow effect (2026-12-19, Dharmesh)
Halki barf (canvas, pointer-events none, reduced-motion par band) sab pages
par, build.py ke SNOW_JS me. Date check code me hai: 26 Dec 2026 tak chalega,
27 Dec se khud band. 27 Dec ke baad SNOW_JS block aur page() me {SNOW_JS}
saaf kar dena.
