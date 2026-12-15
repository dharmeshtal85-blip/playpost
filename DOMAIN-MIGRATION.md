# Playpost domain migration — ready checklist (prepared 2026-12-15)

Status: DEFERRED. Dharmesh said 2026-12-15 "abhi pese nahi hai"; domain after visitors come. Do not prompt to buy until visitors/revenue or he raises it.

Preferred: **playpostdaily.com via Cloudflare Registrar** (~₹1,030/yr flat at 2026-12-15 check, renewal same; Namecheap was ₹1,049 first year then ₹1,842/yr). Recheck availability + final tax-inclusive price at checkout before any payment. He logs in and pays; Muse does setup.

## Switch day, in order (traffic-safe)
1. Buy domain in his Cloudflare account; keep auto-renew ON, WHOIS privacy ON.
2. Point domain to GitHub Pages (Cloudflare DNS, proxied) + set custom domain in repo Pages settings (CNAME file). Enforce HTTPS; wait for cert.
3. Verify old address redirects: https://dharmeshtal85-blip.github.io/playpost/ and a deep page (e.g. /games/wordle/ or current equivalent) must 301 to same path on new domain — no homepage-only redirect.
4. Update build.py / i18n.py base URL, canonical, OG/Twitter URLs, hreflang, sitemap.xml, robots.txt, JSON-LD, RSS feed links, internal absolute links; rebuild, push, verify live 200s + no mixed old-domain canonicals.
5. Google Search Console: add new-domain property, verify (DNS via Cloudflare), submit new sitemap, use Change of Address if eligible, request indexing for homepage + top pages. Keep old property to watch transfer.
6. Analytics: same GA4 property/tag (G-YPFSQHQY8Q) — do not create a new one; update stream URL only. History stays continuous.
7. Update every public link: Instagram @dharmesh.yt bio link, Threads posts/bio, Foundplay listing (playpost-every-daily-game-one-stop) outbound URL, Milepost footer cross-link, Reddit/GitHub profile, Dev.to post if published, /submit + badge embed code, advertise page.
8. Cloudflare settings: Always Use HTTPS, auto HTTPS rewrites, Brotli, cache rules careful with daily drop (HTML short/no cache so 19:30 IST drop shows immediately), Bot Fight only if no false blocks.
9. Post-switch checks for 7 days: GA realtime + daily visitors vs pre-switch baseline, Search Console coverage/impressions, redirect spot-checks, Foundplay click-through. Report real numbers only.

Note: Milepost stays on its github.io address unless Dharmesh decides otherwise; only Playpost moves in this plan.
