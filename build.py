#!/usr/bin/env python3
"""Playpost static site generator. Add a game to games.json, run this, push."""
import json, html, os, re
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://dharmeshtal85-blip.github.io/playpost"
GA = "G-557F78FHSN"
GAMES = json.load(open(os.path.join(ROOT, "games.json")))
CAT_COLORS = {
    "Rare answers": "#b33a2b", "Word": "#2e5e4e", "Logic": "#31597f",
    "Geography": "#7a5c1e", "Movies and music": "#6b3a6e", "Sports": "#1e6b6b",
    "Trivia and guessing": "#8a4b1f", "Fandom": "#4a4a8a",
}
CATS = []
for g in GAMES:
    if g["category"] not in CATS:
        CATS.append(g["category"])

def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def esc(s):
    return html.escape(s, quote=True)

CSS = """
:root{--paper:#f7f2e7;--paper2:#fffdf6;--ink:#1c1a17;--muted:#6b6455;--faint:#9a927e;
--line:#ddd3bd;--accent:#b33a2b;--accent-dark:#8f2b1f}
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--paper);color:var(--ink);font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
a{color:inherit}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px}
.masthead{border-bottom:3px double var(--ink);padding:20px 0 14px;text-align:center}
.masthead .dateline{display:flex;justify-content:space-between;font:12px/1 ui-monospace,Menlo,monospace;color:var(--muted);text-transform:none;padding-bottom:10px}
.logo{font:700 52px/1 Georgia,"Times New Roman",serif;letter-spacing:-1px;text-decoration:none}
.logo span{color:var(--accent)}
.tagline{font:italic 16px Georgia,serif;color:var(--muted);margin-top:6px}
nav.main{display:flex;gap:4px;flex-wrap:wrap;justify-content:center;border-bottom:1px solid var(--ink);padding:8px 0}
nav.main a{text-decoration:none;font-size:14px;font-weight:600;padding:4px 10px;border-radius:4px}
nav.main a:hover{background:#eee4cd}
nav.main a.cta{color:var(--accent-dark)}
.hero{padding:36px 0 8px;text-align:center}
.hero h1{font:700 34px/1.2 Georgia,serif;max-width:640px;margin:0 auto}
.hero p{color:var(--muted);max-width:560px;margin:12px auto 0}
.postmark{display:inline-block;border:2px solid var(--accent);color:var(--accent-dark);border-radius:50%;
width:92px;height:92px;padding-top:16px;font:700 11px/1.35 ui-monospace,Menlo,monospace;text-align:center;
transform:rotate(-8deg);opacity:.85;margin-top:18px}
h2.section{font:700 24px Georgia,serif;border-bottom:2px solid var(--ink);padding-bottom:6px;margin:40px 0 4px}
.section-note{color:var(--muted);font-size:14px;margin:6px 0 16px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:14px}
.card{background:var(--paper2);border:1px solid var(--line);border-radius:6px;padding:16px;display:flex;gap:14px;
text-decoration:none;transition:border-color .15s,transform .15s}
.card:hover{border-color:var(--ink);transform:translateY(-1px)}
.stamp{flex:0 0 52px;height:60px;border:2px dashed var(--faint);border-radius:3px;display:flex;align-items:center;
justify-content:center;font:700 26px Georgia,serif;color:#fff;transform:rotate(-2deg)}
.card h3{font:700 17px/1.25 Georgia,serif}
.card p{font-size:13.5px;color:var(--muted);margin-top:4px}
.meta{font:11.5px ui-monospace,Menlo,monospace;color:var(--faint);margin-top:8px}
.ours-label{display:inline-block;background:var(--accent);color:#fff;font-size:11px;font-weight:700;
padding:1px 7px;border-radius:3px;vertical-align:2px;margin-left:6px}
.feature{display:flex;gap:24px;background:var(--paper2);border:1px solid var(--ink);border-radius:6px;
padding:24px;margin-top:20px;align-items:center;flex-wrap:wrap}
.feature .stamp{flex-basis:84px;height:96px;font-size:44px}
.feature h2{font:700 30px Georgia,serif}
.feature p{color:var(--muted);max-width:520px;margin-top:6px}
.btn{display:inline-block;background:var(--accent);color:#fff;text-decoration:none;font-weight:700;
padding:12px 26px;border-radius:6px;margin-top:14px}
.btn:hover{background:var(--accent-dark)}
.btn.ghost{background:transparent;color:var(--accent-dark);border:1.5px solid var(--accent)}
.catlinks{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.catlinks a{border:1px solid var(--line);background:var(--paper2);border-radius:999px;padding:6px 14px;
text-decoration:none;font-size:14px;font-weight:600}
.catlinks a:hover{border-color:var(--ink)}
.faq{max-width:720px}
.faq h3{font:700 17px Georgia,serif;margin:20px 0 4px}
.faq p{color:var(--muted)}
.crumbs{font-size:13px;color:var(--muted);padding:18px 0 0}
.crumbs a{color:var(--accent-dark)}
.gamehead{display:flex;gap:22px;align-items:flex-start;padding:22px 0 6px;flex-wrap:wrap}
.gamehead .stamp{flex-basis:76px;height:88px;font-size:40px}
.gamehead h1{font:700 40px/1.1 Georgia,serif}
.lede{font-size:18px;color:var(--muted);max-width:640px;margin-top:8px}
.facts{display:flex;gap:28px;flex-wrap:wrap;border-top:1px solid var(--line);border-bottom:1px solid var(--line);
padding:14px 0;margin:22px 0}
.facts div b{display:block;font:700 12px ui-monospace,Menlo,monospace;color:var(--faint);text-transform:uppercase;letter-spacing:.5px}
.facts div span{font-weight:600}
.prose{max-width:720px}
.prose h2{font:700 22px Georgia,serif;margin:28px 0 8px}
.prose p{margin-bottom:12px;color:#33302a}
.prose ul{margin:0 0 12px 20px;color:#33302a}
footer{border-top:3px double var(--ink);margin-top:56px;padding:22px 0 34px;color:var(--muted);font-size:14px}
footer .cols{display:flex;gap:40px;flex-wrap:wrap;justify-content:space-between}
footer a{color:var(--accent-dark)}
@media(max-width:640px){.logo{font-size:40px}.hero h1{font-size:27px}.gamehead h1{font-size:32px}
.masthead .dateline{font-size:10.5px}}
"""

def page(title, desc, path, body, jsonld=None):
    url = BASE + path
    ld = ""
    if jsonld:
        ld = '<script type="application/ld+json">' + json.dumps(jsonld) + "</script>"
    nav = "".join(f'<a href="{BASE}/categories/{slugify(c)}/">{esc(c)}</a>' for c in CATS)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow">
<meta name="theme-color" content="#f7f2e7">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Playpost">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Crect x='8' y='8' width='84' height='84' fill='%23b33a2b'/%3E%3Ctext x='50' y='72' font-size='62' font-family='Georgia' font-weight='bold' fill='%23f7f2e7' text-anchor='middle'%3EP%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="{BASE}/style.css">
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{GA}');</script>
{ld}
</head>
<body>
<header class="masthead"><div class="wrap">
<div class="dateline"><span id="dateline">Today's edition</span><span>Free daily games, delivered daily</span><span id="edition"></span></div>
<a class="logo" href="{BASE}/">Play<span>post</span></a>
<div class="tagline">Every daily game. One stop.</div>
</div></header>
<nav class="main wrap"><a href="{BASE}/">Front page</a>{nav}<a class="cta" href="{BASE}/submit/">Submit your game</a></nav>
<main class="wrap">
{body}
</main>
<footer><div class="wrap cols">
<div><b>Playpost</b> — a daily-games directory.<br>Every game listed here is free to play in your browser.<br>Playpost is not affiliated with the games it lists.</div>
<div><a href="{BASE}/about/">About</a> · <a href="{BASE}/submit/">Submit a game</a><br>Made by the team behind <a href="https://dharmeshtal85-blip.github.io/milepost-game/" rel="noopener">Milepost</a></div>
</div></footer>
<script>
(function(){{var d=new Date();var days=["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"];
var months=["January","February","March","April","May","June","July","August","September","October","November","December"];
document.getElementById("dateline").textContent=days[d.getDay()]+", "+months[d.getMonth()]+" "+d.getDate()+", "+d.getFullYear();
var ed=Math.floor((d-new Date(2026,0,1))/864e5)+1;
document.getElementById("edition").textContent="Edition No. "+ed;}})();
</script>
</body>
</html>"""

def stamp(g):
    color = CAT_COLORS[g["category"]]
    return f'<div class="stamp" style="background:{color}" aria-hidden="true">{esc(g["name"][0])}</div>'

def card(g):
    ours = '<span class="ours-label">Our game</span>' if g.get("ours") else ""
    phone = "Phone-friendly" if g["phone"] else "Best on desktop"
    return (f'<a class="card" href="{BASE}/games/{g["slug"]}/">{stamp(g)}<div>'
            f'<h3>{esc(g["name"])}{ours}</h3><p>{esc(g["description"])}</p>'
            f'<div class="meta">{esc(g["category"])} · ~{g["minutes"]} min · {phone}</div></div></a>')

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(content)

# ---- homepage ----
ours = next(g for g in GAMES if g.get("ours"))
picks = [g for g in GAMES if g.get("pick") and not g.get("ours")]
newest = list(reversed(GAMES))[:8]
faq = [
    ("What is a daily game?", "A daily game gives everyone the same puzzle once a day, then resets at midnight. Wordle is the famous example. Because everyone plays the same puzzle, scores are easy to compare and share — and because there is only one a day, it takes minutes, not hours."),
    ("Are all the games on Playpost free?", "Yes. Every game listed here can be played free in your browser with no download. A few offer optional paid extras on their own sites, and each listing says so."),
    ("Do I need an account?", "Not for Playpost — there is nothing to sign up for here. A handful of listed games (the LinkedIn and some New York Times ones) ask for their own free account on their site."),
    ("How do I get my daily game listed?", "Listing is free. Head to the submit page and send us your game's link, a one-line description and its category. If it is a real daily game that plays free in the browser, it goes in."),
    ("When do the puzzles reset?", "Each game keeps its own schedule — most reset at midnight in their home timezone, so a fresh puzzle is usually waiting every morning wherever you are."),
]
body = f"""
<section class="hero">
<h1>Every daily game worth your coffee break, in one edition</h1>
<p>Playpost collects {len(GAMES)} free daily games — word puzzles, geography, rare-answer games, sports grids and more. One puzzle a day, each. Pick yours and play.</p>
<div class="postmark">DAILY<br>EDITION<br>EST. 2026</div>
</section>
<div class="feature">{stamp(ours)}<div>
<h2>{esc(ours["name"])}<span class="ours-label">Our game</span></h2>
<p>{esc(ours["description"])} {esc(ours["how"])}</p>
<a class="btn" href="{ours["url"]}" rel="noopener">Play today's Milepost</a>
<a class="btn ghost" href="{BASE}/games/milepost/">About the game</a>
</div></div>
<h2 class="section">Editor's picks</h2>
<p class="section-note">The daily games we would hand to a friend first.</p>
<div class="grid">{''.join(card(g) for g in picks)}</div>
<h2 class="section">Browse by section</h2>
<div class="catlinks">{''.join(f'<a href="{BASE}/categories/{slugify(c)}/">{esc(c)} ({sum(1 for g in GAMES if g["category"]==c)})</a>' for c in CATS)}</div>
"""
for c in CATS:
    games = [g for g in GAMES if g["category"] == c]
    body += (f'<h2 class="section">{esc(c)}</h2><p class="section-note">{len(games)} daily games</p>'
             f'<div class="grid">{"".join(card(g) for g in games)}</div>')
body += f"""
<h2 class="section">Newest additions</h2>
<p class="section-note">Fresh stamps in the album.</p>
<div class="grid">{''.join(card(g) for g in newest)}</div>
<h2 class="section">Questions, answered</h2>
<div class="faq">{''.join(f'<h3>{esc(q)}</h3><p>{esc(a)}</p>' for q,a in faq)}</div>
<div class="feature"><div>
<h2>Made a daily game?</h2>
<p>List it on Playpost for free and put it in front of people who play a puzzle every single morning.</p>
<a class="btn" href="{BASE}/submit/">Submit your game</a>
</div></div>
"""
ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": "Playpost",
       "url": BASE + "/", "description": "Every daily game. One stop."},
      {"@context": "https://schema.org", "@type": "ItemList", "name": "Daily games on Playpost",
       "numberOfItems": len(GAMES),
       "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": g["name"],
                            "url": f'{BASE}/games/{g["slug"]}/'} for i, g in enumerate(GAMES)]},
      {"@context": "https://schema.org", "@type": "FAQPage",
       "mainEntity": [{"@type": "Question", "name": q,
                       "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
write("index.html", page("Playpost — Every Daily Game. One Stop.",
      f"{len(GAMES)} free daily games in one place: Wordle-style word puzzles, geography, rare-answer games, sports grids and more. One puzzle a day, each.",
      "/", body, ld))

# ---- game pages ----
for g in GAMES:
    similar = [x for x in GAMES if x["category"] == g["category"] and x["slug"] != g["slug"]][:4]
    ours = '<span class="ours-label">Our game</span>' if g.get("ours") else ""
    b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / <a href="{BASE}/categories/{slugify(g['category'])}/">{esc(g['category'])}</a> / {esc(g['name'])}</div>
<div class="gamehead">{stamp(g)}<div>
<h1>{esc(g['name'])}{ours}</h1>
<p class="lede">{esc(g['description'])}</p>
<a class="btn" href="{g['url']}" rel="noopener">Play {esc(g['name'])} free</a>
</div></div>
<div class="facts">
<div><b>Section</b><span>{esc(g['category'])}</span></div>
<div><b>Time to play</b><span>About {g['minutes']} minutes</span></div>
<div><b>On your phone</b><span>{'Yes, phone-friendly' if g['phone'] else 'Best on a bigger screen'}</span></div>
<div><b>Cost</b><span>{esc(g['free'])}</span></div>
<div><b>New puzzle</b><span>Every day</span></div>
</div>
<div class="prose">
<h2>How {esc(g['name'])} works</h2>
<p>{esc(g['how'])}</p>
<p>{esc(g['name'])} is a daily game, which means everyone gets the same puzzle and it resets once a day. It plays free in your browser — no download, and the Play button above takes you straight to the game on its own site.</p>
</div>
<h2 class="section">More {esc(g['category'].lower())} games</h2>
<div class="grid">{''.join(card(x) for x in similar)}</div>
"""
    ld = {"@context": "https://schema.org", "@type": "VideoGame", "name": g["name"],
          "url": g["url"], "description": g["description"], "genre": g["category"],
          "gamePlatform": "Web browser", "isAccessibleForFree": True,
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
    write(f"games/{g['slug']}/index.html",
          page(f"{g['name']} — Play the Daily Game Free | Playpost",
               f"{g['description']} Play {g['name']} free in your browser, one puzzle a day.",
               f"/games/{g['slug']}/", b, ld))

# ---- category pages ----
CAT_BLURB = {
    "Rare answers": "Prompts where the obvious answer scores least. Think sideways, score big.",
    "Word": "Letters, clues and hidden words — the classic daily ritual.",
    "Logic": "Grids, queens, paths and equations. Pure reasoning, a few minutes a day.",
    "Geography": "Countries, flags, silhouettes and street corners from all over the map.",
    "Movies and music": "Name the film, name the song, name the face — from the smallest clue.",
    "Sports": "Grids and guessing games for people who know the roster by heart.",
    "Trivia and guessing": "Photos, prices, dishes and categories. How close can you get?",
    "Fandom": "Daily guessing games built around the worlds fans live in.",
}
for c in CATS:
    games = [g for g in GAMES if g["category"] == c]
    b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / {esc(c)}</div>
<section class="hero"><h1>{esc(c)} daily games</h1><p>{esc(CAT_BLURB[c])}</p></section>
<div class="grid">{''.join(card(g) for g in games)}</div>
<h2 class="section">Other sections</h2>
<div class="catlinks">{''.join(f'<a href="{BASE}/categories/{slugify(x)}/">{esc(x)}</a>' for x in CATS if x != c)}</div>
"""
    write(f"categories/{slugify(c)}/index.html",
          page(f"{c} Daily Games — Free to Play | Playpost",
               f"{len(games)} free {c.lower()} daily games. {CAT_BLURB[c]}",
               f"/categories/{slugify(c)}/", b))

# ---- submit + about ----
issue = ("https://github.com/dharmeshtal85-blip/playpost/issues/new"
         "?title=New+game+submission%3A+GAME+NAME"
         "&body=Game+name%3A%0APlay+link%3A%0AOne-line+description%3A%0ACategory%3A%0A"
         "Minutes+to+play%3A%0APhone-friendly%3F%3A%0A")
b = f"""
<section class="hero"><h1>Submit your daily game</h1>
<p>Listing on Playpost is free. If your game gives everyone one puzzle a day and plays free in the browser, it belongs in the edition.</p></section>
<div class="prose">
<h2>What we list</h2>
<ul>
<li>One puzzle a day (or a daily set), the same for every player</li>
<li>Free to play in the browser, no download</li>
<li>Works on phones, or honestly labelled if it does not</li>
<li>Your own game, or one you have the right to submit</li>
</ul>
<h2>How to submit</h2>
<p>Open a submission on our GitHub and fill in the game's name, play link, a one-line description, its category, roughly how many minutes it takes, and whether it is phone-friendly. We check every link by hand before it goes in.</p>
<p><a class="btn" href="{issue}" rel="noopener">Submit via GitHub</a></p>
<h2>Getting more players</h2>
<p>Every listed game gets its own page on Playpost and a place in its section. Featured and sponsored placements are coming as the readership grows — list now and you will be first to hear.</p>
</div>
"""
write("submit/index.html", page("Submit Your Daily Game — Free Listing | Playpost",
      "List your daily game on Playpost for free and reach people who play a puzzle every morning.",
      "/submit/", b))

b = f"""
<section class="hero"><h1>About Playpost</h1>
<p>Every daily game. One stop.</p></section>
<div class="prose">
<p>Daily games are the best habit the internet has produced in years: one puzzle, a few minutes, the same challenge for everyone, then done until tomorrow. The trouble is keeping track of them. There are hundreds now, scattered across the web, and the good ones are easy to miss.</p>
<p>Playpost is a directory of {len(GAMES)} free daily games, organised like a morning paper — sections for word games, geography, rare-answer games, sports grids and more, with a new edition every day. We link out to each game on its own site; the games themselves belong to their makers, and Playpost is not affiliated with them.</p>
<p>Playpost is made by the team behind <a href="https://dharmeshtal85-blip.github.io/milepost-game/" rel="noopener">Milepost</a>, a daily rare-answer road trip game. If you make a daily game, <a href="{BASE}/submit/">list it here for free</a>.</p>
</div>
"""
write("about/index.html", page("About Playpost — Every Daily Game. One Stop.",
      "Playpost is a directory of free daily games, organised like a morning paper. One puzzle a day, each.",
      "/about/", b))

# ---- sitemap, robots, css ----
urls = ["/", "/submit/", "/about/"] + [f"/games/{g['slug']}/" for g in GAMES] + \
       [f"/categories/{slugify(c)}/" for c in CATS]
today = date.today().isoformat()
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    sm.append(f"<url><loc>{BASE}{u}</loc><lastmod>{today}</lastmod></url>")
sm.append("</urlset>")
write("sitemap.xml", "\n".join(sm))
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
write("style.css", CSS.strip() + "\n")
print(f"Built {len(urls)} pages, {len(GAMES)} games, {len(CATS)} categories")
