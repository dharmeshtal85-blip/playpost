# Google site name fix — 2026-12-18

Problem: Google showed "GitHub Pages documentation" as the site name, not Playpost.
Root cause (Google Search Central, site-names doc): Google supports one site
name per domain/subdomain, taken from the ROOT homepage; subdirectory site
names (…github.io/playpost/) are NOT supported. The subdomain root
(https://dharmeshtal85-blip.github.io/) was only an instant meta-refresh
redirect with no WebSite schema, no og:site_name, no favicon.

Fix shipped + live-verified 2026-12-18:
- Root repo (dharmeshtal85-blip.github.io, commit 57af2d7): root is now a real
  crawlable Playpost homepage — H1 "Playpost", title "Playpost — Free Daily
  Games to Play Today", og:site_name/application-name "Playpost", canonical
  root, WebSite JSON-LD name "Playpost", alternateName ["Playpost Daily", …]
  (Dharmesh: Playpost Daily also acceptable), url = root. Favicon.ico (48px)
  + icon-192 + apple-touch-icon at root. sitemap-root.xml added to root
  sitemap index (lastmod 2026-12-18).
- Playpost repo (commit 40bb62fe): build.py + i18n.py WebSite schema now
  name "Playpost", alternateName starts "Playpost Daily", url = subdomain
  root — identical name signals on root, /playpost/ and language homepages.
- Live: root 200 with new title/schema, favicon.ico 200, sitemap-root.xml
  200, /playpost/ schema updated. IndexNow ping returned 403 (known
  intermittent; Google does not use IndexNow anyway).

Still needed — Google Search Console (browser, Dharmesh account):
1. Property https://dharmeshtal85-blip.github.io/ → URL Inspection →
   https://dharmeshtal85-blip.github.io/ → Test Live URL → Request Indexing.
2. Same for https://dharmeshtal85-blip.github.io/playpost/
3. Sitemaps → resubmit sitemap.xml (root property) and
   playpost/sitemap_index.xml (Playpost property). Note: sitemaps showed
   "Couldn't fetch" on 2026-12-18 despite live valid XML.
4. No manual site-name change exists in GSC; Google regenerates it after
   recrawling the root homepage. Expect days, not minutes. Do not promise a date.
Long-term: own domain (playpostdaily.com, deferred) makes the site name
fully ours; until then root homepage carries the Playpost name for the
whole github.io subdomain (Milepost pages will share it — one name per subdomain).
